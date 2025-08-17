from datetime import datetime
from typing import Optional, List, Any
from pydantic import BaseModel, Field
from pydantic_core import core_schema
from bson import ObjectId

class PyObjectId(ObjectId):
    @classmethod
    def __get_pydantic_core_schema__(
        cls, _source_type: Any, _handler: Any
    ) -> core_schema.CoreSchema:
        return core_schema.json_or_python_schema(
            json_schema=core_schema.str_schema(),
            python_schema=core_schema.union_schema([
                core_schema.is_instance_schema(ObjectId),
                core_schema.chain_schema([
                    core_schema.str_schema(),
                    core_schema.no_info_plain_validator_function(cls.validate),
                ])
            ]),
            serialization=core_schema.plain_serializer_function_ser_schema(
                lambda instance: str(instance)
            ),
        )

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid objectid")
        return ObjectId(v)

class ModuleProgress(BaseModel):
    moduleId: int
    timeSpent: int = 0  # minutes
    completed: bool = False
    completedAt: Optional[datetime] = None
    lastAccessed: datetime = Field(default_factory=datetime.utcnow)
    quizScore: Optional[int] = None
    quizAnswers: List[int] = []

class FinalExamAttempt(BaseModel):
    attemptDate: datetime = Field(default_factory=datetime.utcnow)
    score: int
    passed: bool
    answers: List[int]
    timeSpent: int  # minutes

class UserProgress(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    userId: PyObjectId
    modules: List[ModuleProgress] = []
    totalTimeSpent: int = 0  # minutes
    courseStarted: datetime = Field(default_factory=datetime.utcnow)
    courseCompleted: bool = False
    courseCompletedAt: Optional[datetime] = None
    finalExamAttempts: List[FinalExamAttempt] = []
    certificateIssued: bool = False
    certificateId: Optional[str] = None

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class TimeUpdateRequest(BaseModel):
    moduleId: int
    timeSpent: int

class ModuleCompleteRequest(BaseModel):
    moduleId: int
    quizScore: int
    quizAnswers: List[int]

class QuizSubmissionRequest(BaseModel):
    moduleId: int
    answers: List[int]
    timeSpent: int

class FinalExamSubmissionRequest(BaseModel):
    answers: List[int]
    timeSpent: int

class ProgressResponse(BaseModel):
    modules: List[ModuleProgress]
    totalTimeSpent: int
    courseCompleted: bool
    finalExamAttempts: List[FinalExamAttempt]
    certificateIssued: bool
    certificateId: Optional[str] = None