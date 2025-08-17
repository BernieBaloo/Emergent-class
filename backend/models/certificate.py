from datetime import datetime
from typing import Optional, Any
from pydantic import BaseModel, Field
from pydantic_core import core_schema
from bson import ObjectId
import uuid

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