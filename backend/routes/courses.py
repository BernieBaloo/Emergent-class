from fastapi import APIRouter, HTTPException, status, Depends
from motor.motor_asyncio import AsyncIOMotorDatabase
from typing import List

from ..data.course_data import COURSE_MODULES, FINAL_EXAM, COURSE_REQUIREMENTS
from ..models.course import CourseModule, FinalExam, CourseRequirements
from ..server import get_database

router = APIRouter(prefix="/courses", tags=["courses"])

@router.get("/modules", response_model=dict)
async def get_course_modules():
    """Get all course modules"""
    return {"modules": COURSE_MODULES}

@router.get("/final-exam", response_model=dict)
async def get_final_exam():
    """Get final exam questions"""
    return {"exam": FINAL_EXAM}

@router.get("/requirements", response_model=dict)
async def get_course_requirements():
    """Get course requirements"""
    return {"requirements": COURSE_REQUIREMENTS}

@router.get("/quiz/{module_id}", response_model=dict)
async def get_module_quiz(module_id: int):
    """Get quiz questions for a specific module"""
    
    # Find the module
    module = None
    for mod in COURSE_MODULES:
        if mod["id"] == module_id:
            module = mod
            break
    
    if not module:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Module not found"
        )
    
    return {"questions": module["quiz"]["questions"]}