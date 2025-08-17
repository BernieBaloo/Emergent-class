from fastapi import APIRouter, HTTPException, status, Depends, Response
from motor.motor_asyncio import AsyncIOMotorDatabase
from bson import ObjectId
from datetime import datetime

from ..models.certificate import Certificate, CertificateResponse, CertificateVerificationRequest, CertificateVerificationResponse
from ..auth import get_current_user_id
from ..server import get_database

router = APIRouter(prefix="/certificate", tags=["certificates"])

@router.get("/", response_model=CertificateResponse)
async def get_user_certificate(
    current_user_id: str = Depends(get_current_user_id),
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Get user's certificate"""
    
    cert_data = await db.certificates.find_one({"userId": ObjectId(current_user_id)})
    if not cert_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certificate not found"
        )
    
    certificate = Certificate(**cert_data)
    return CertificateResponse.from_certificate(certificate)

@router.get("/download/{certificate_id}")
async def download_certificate(
    certificate_id: str,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Download certificate as PDF (simplified for demo)"""
    
    cert_data = await db.certificates.find_one({"certificateId": certificate_id})
    if not cert_data:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Certificate not found"
        )
    
    certificate = Certificate(**cert_data)
    
    # In a real implementation, this would generate a PDF
    # For now, return a simple text representation
    certificate_text = f"""
NEW YORK STATE DEFENSIVE DRIVING COURSE
Point and Insurance Reduction Program (PIRP)

CERTIFICATE OF COMPLETION

This certifies that {certificate.studentName}
has successfully completed the New York State approved
defensive driving course meeting all requirements of the
Point and Insurance Reduction Program.

Certificate ID: {certificate.certificateId}
Completion Date: {certificate.completionDate.strftime('%B %d, %Y')}
Final Exam Score: {certificate.finalExamScore}%
Total Course Time: {certificate.totalCourseTime / 60:.1f} hours

This certificate validates completion of a NYS DMV approved course
and qualifies the holder for up to 4 points reduction and 10%
insurance discount for 3 years.
"""
    
    return Response(
        content=certificate_text,
        media_type="text/plain",
        headers={"Content-Disposition": f"attachment; filename=certificate_{certificate_id}.txt"}
    )

@router.post("/verify", response_model=CertificateVerificationResponse)
async def verify_certificate(
    verification_data: CertificateVerificationRequest,
    db: AsyncIOMotorDatabase = Depends(get_database)
):
    """Verify a certificate by ID"""
    
    cert_data = await db.certificates.find_one({"certificateId": verification_data.certificateId})
    
    if not cert_data:
        return CertificateVerificationResponse(valid=False)
    
    certificate = Certificate(**cert_data)
    
    return CertificateVerificationResponse(
        valid=certificate.isValid,
        studentInfo=certificate.studentName,
        completionDate=certificate.completionDate,
        finalExamScore=certificate.finalExamScore
    )