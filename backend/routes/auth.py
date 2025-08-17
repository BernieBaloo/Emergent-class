from fastapi import APIRouter, HTTPException, status, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from datetime import datetime, timedelta
from bson import ObjectId

from models.user import User, UserCreate, UserLogin, UserResponse, hash_password, verify_password
from auth import create_access_token, get_current_user_id
from database import get_database

router = APIRouter(prefix="/auth", tags=["authentication"])

@router.post("/register", response_model=dict)
async def register_user(user_data: UserCreate, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Register a new user"""
    
    # Check if user already exists
    existing_user = await db.users.find_one({"email": user_data.email})
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Validate age (must be 18 or older for defensive driving course)
    # Make both datetimes timezone-naive for comparison
    now = datetime.now()
    birth_date = user_data.dateOfBirth.replace(tzinfo=None) if user_data.dateOfBirth.tzinfo else user_data.dateOfBirth
    age = (now - birth_date).days / 365.25
    if age < 18:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Must be 18 or older to take defensive driving course"
        )
    
    # Hash password and create user
    hashed_password = hash_password(user_data.password)
    user = User(
        email=user_data.email,
        password=hashed_password,
        firstName=user_data.firstName,
        lastName=user_data.lastName,
        phone=user_data.phone,
        dateOfBirth=user_data.dateOfBirth
    )
    
    # Insert user into database
    result = await db.users.insert_one(user.dict(by_alias=True))
    # The ID is already set by the model's default_factory
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return {
        "user": UserResponse.from_user(user),
        "token": access_token,
        "token_type": "bearer"
    }

@router.post("/login", response_model=dict)
async def login_user(user_credentials: UserLogin, db: AsyncIOMotorDatabase = Depends(get_database)):
    """Login user"""
    
    # Find user by email
    user_data = await db.users.find_one({"email": user_credentials.email})
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    user = User(**user_data)
    
    # Verify password
    if not verify_password(user_credentials.password, user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
    
    # Create access token
    access_token = create_access_token(data={"sub": str(user.id)})
    
    return {
        "user": UserResponse.from_user(user),
        "token": access_token,
        "token_type": "bearer"
    }

@router.get("/profile", response_model=UserResponse)
async def get_user_profile(
    current_user_id: str = Depends(get_current_user_id),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get current user profile"""
    
    user_data = await db.users.find_one({"_id": ObjectId(current_user_id)})
    if not user_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user = User(**user_data)
    return UserResponse.from_user(user)