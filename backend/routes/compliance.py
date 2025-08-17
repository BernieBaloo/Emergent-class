"""
API routes for course compliance validation
"""

from fastapi import APIRouter, Depends, HTTPException
from typing import Dict, Any
import logging
from ..course_compliance_validator import CourseComplianceValidator, validate_course_compliance, get_compliance_report
from ..models.auth import User
from ..utils.auth import get_current_user

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/api/compliance/validate", response_model=Dict[str, Any])
async def validate_course_compliance_endpoint(current_user: User = Depends(get_current_user)):
    """
    Validate complete course compliance with NYS IPIRP requirements
    Returns detailed validation results
    """
    try:
        logger.info(f"Running compliance validation requested by user: {current_user.email}")
        
        validation_results = validate_course_compliance()
        
        logger.info(f"Compliance validation completed - Overall compliant: {validation_results.get('overall_compliant', False)}")
        
        return {
            "success": True,
            "validation_results": validation_results,
            "user": current_user.email
        }
        
    except Exception as e:
        logger.error(f"Error during compliance validation: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Compliance validation failed: {str(e)}")

@router.get("/api/compliance/report")
async def get_compliance_report_endpoint(current_user: User = Depends(get_current_user)):
    """
    Get formatted compliance report as text
    """
    try:
        logger.info(f"Compliance report requested by user: {current_user.email}")
        
        report = get_compliance_report()
        
        return {
            "success": True,
            "report": report,
            "user": current_user.email
        }
        
    except Exception as e:
        logger.error(f"Error generating compliance report: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Compliance report generation failed: {str(e)}")

@router.get("/api/compliance/summary")
async def get_compliance_summary(current_user: User = Depends(get_current_user)):
    """
    Get quick compliance summary with key metrics
    """
    try:
        validator = CourseComplianceValidator()
        results = validator.validate_full_course()
        
        # Extract key metrics for quick summary
        summary = {
            "overall_compliant": results["overall_compliant"],
            "total_issues": results["total_issues"],
            "modules_count": len(results.get("module_compliance", {})),
            "compliant_modules": sum(1 for m in results.get("module_compliance", {}).values() if m["compliant"]),
            "time_compliance": results.get("time_compliance", {}),
            "exam_compliant": results.get("exam_compliance", {}).get("compliant", False),
            "critical_issues": len([i for i in results.get("detailed_issues", []) if i["severity"] == "critical"]),
            "high_issues": len([i for i in results.get("detailed_issues", []) if i["severity"] == "high"])
        }
        
        return {
            "success": True,
            "summary": summary,
            "user": current_user.email
        }
        
    except Exception as e:
        logger.error(f"Error generating compliance summary: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Compliance summary generation failed: {str(e)}")