from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from bson import ObjectId
from .user import PyObjectId
import uuid

class Certificate(BaseModel):
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    certificateId: str = Field(default_factory=lambda: f"PIRP-{uuid.uuid4().hex[:12].upper()}")
    userId: PyObjectId
    studentName: str
    completionDate: datetime = Field(default_factory=datetime.utcnow)
    finalExamScore: int
    totalCourseTime: int  # minutes
    isValid: bool = True
    createdAt: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        allow_population_by_field_name = True
        arbitrary_types_allowed = True
        json_encoders = {ObjectId: str}

class CertificateResponse(BaseModel):
    certificateId: str
    studentName: str
    completionDate: datetime
    finalExamScore: int
    totalCourseTime: float  # hours
    isValid: bool

    @classmethod
    def from_certificate(cls, cert: Certificate):
        return cls(
            certificateId=cert.certificateId,
            studentName=cert.studentName,
            completionDate=cert.completionDate,
            finalExamScore=cert.finalExamScore,
            totalCourseTime=round(cert.totalCourseTime / 60, 1),  # Convert to hours
            isValid=cert.isValid
        )

class CertificateVerificationRequest(BaseModel):
    certificateId: str

class CertificateVerificationResponse(BaseModel):
    valid: bool
    studentInfo: Optional[str] = None
    completionDate: Optional[datetime] = None
    finalExamScore: Optional[int] = None