#!/usr/bin/env python3
"""
Debug user profile issue
"""

import requests
import json
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://ny-safe-driver.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

def test_user_profile():
    import uuid
    unique_id = str(uuid.uuid4())[:8]
    # First register a user
    user_data = {
        "email": f"debug.user.{unique_id}@email.com",
        "password": "SecurePass123!",
        "firstName": "Debug",
        "lastName": "User",
        "phone": "518-555-0123",
        "dateOfBirth": "1990-03-15T00:00:00.000Z"
    }
    
    # Register
    response = requests.post(f"{API_BASE_URL}/auth/register", json=user_data)
    if response.status_code == 200:
        data = response.json()
        token = data["token"]
        user_id = data["user"]["id"]
        print(f"✅ User registered successfully. ID: {user_id}")
        print(f"Token: {token[:50]}...")
        
        # Try to get profile
        headers = {"Authorization": f"Bearer {token}"}
        profile_response = requests.get(f"{API_BASE_URL}/auth/profile", headers=headers)
        print(f"Profile response status: {profile_response.status_code}")
        if profile_response.status_code == 200:
            profile_data = profile_response.json()
            print(f"✅ Profile retrieved: {profile_data['email']}")
        else:
            print(f"❌ Profile failed: {profile_response.text}")
    else:
        print(f"❌ Registration failed: {response.text}")

if __name__ == "__main__":
    test_user_profile()