"""
NYS DMV IPIRP Course Compliance Validator

This module provides comprehensive validation to ensure all course modules
meet the New York State DMV IPIRP (Internet Point and Insurance Reduction Program) requirements.

IPIRP Requirements:
1. Accurate reading time calculations (250 words per minute average)
2. Relevant inactive videos for each module
3. Interactive graphs/charts with minimum viewing times
4. Total course time of at least 320 minutes (5 hours 20 minutes)
5. 8 mandatory modules covering specific defensive driving topics
6. Final exam with 80% passing requirement
"""

from typing import Dict, List, Any, Tuple
from data.course_data import COURSE_MODULES, FINAL_EXAM, COURSE_REQUIREMENTS
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class CourseComplianceValidator:
    """Validates NYS IPIRP compliance for defensive driving course content"""
    
    # IPIRP Constants
    READING_SPEED_WPM = 250  # Average reading speed in words per minute
    REQUIRED_MODULES = 8
    MINIMUM_COURSE_TIME = 320  # minutes
    REQUIRED_PASSING_SCORE = 80  # percentage
    
    def __init__(self):
        self.validation_results = {
            "overall_compliant": False,
            "total_issues": 0,
            "module_compliance": {},
            "time_compliance": {},
            "content_compliance": {},
            "exam_compliance": {},
            "detailed_issues": []
        }
    
    def validate_full_course(self) -> Dict[str, Any]:
        """
        Performs comprehensive IPIRP compliance validation
        Returns detailed validation results
        """
        logger.info("Starting comprehensive IPIRP compliance validation...")
        
        # Reset validation results
        self.validation_results = {
            "overall_compliant": False,
            "total_issues": 0,
            "module_compliance": {},
            "time_compliance": {},
            "content_compliance": {},
            "exam_compliance": {},
            "detailed_issues": []
        }
        
        # Validate each component
        self._validate_module_count()
        self._validate_total_time_requirement()
        self._validate_individual_modules()
        self._validate_final_exam()
        self._validate_course_requirements()
        
        # Determine overall compliance
        self.validation_results["overall_compliant"] = self.validation_results["total_issues"] == 0
        
        # Log summary
        if self.validation_results["overall_compliant"]:
            logger.info("✅ Course is fully IPIRP compliant!")
        else:
            logger.warning(f"❌ Course has {self.validation_results['total_issues']} compliance issues")
            
        return self.validation_results
    
    def _validate_module_count(self):
        """Validate that exactly 8 modules are present"""
        actual_count = len(COURSE_MODULES)
        
        if actual_count != self.REQUIRED_MODULES:
            issue = f"Course has {actual_count} modules, but IPIRP requires exactly {self.REQUIRED_MODULES}"
            self._add_issue("module_count", issue, "critical")
        else:
            logger.info(f"✅ Module count validation passed: {actual_count} modules")
    
    def _validate_total_time_requirement(self):
        """Validate total course time meets IPIRP requirements"""
        total_duration = sum(module.get("duration", 0) for module in COURSE_MODULES)
        
        # Calculate content time from sections, videos, and charts
        total_reading_time = 0
        total_video_time = 0
        total_chart_time = 0
        
        for module in COURSE_MODULES:
            # Reading time from sections
            if "content" in module and "sections" in module["content"]:
                for section in module["content"]["sections"]:
                    total_reading_time += section.get("readingTimeSeconds", 0)
            
            # Video time
            if "videos" in module:
                for video in module["videos"]:
                    total_video_time += video.get("duration", 0)
            
            # Chart time
            if "charts" in module:
                for chart in module["charts"]:
                    total_chart_time += chart.get("minViewTime", 0)
        
        calculated_content_minutes = (total_reading_time + total_video_time + total_chart_time) / 60
        
        self.validation_results["time_compliance"] = {
            "required_minutes": self.MINIMUM_COURSE_TIME,
            "declared_total_duration": total_duration,
            "content_minutes": round(calculated_content_minutes, 2),
            "reading_time_seconds": total_reading_time,
            "video_time_seconds": total_video_time,
            "chart_time_seconds": total_chart_time,
            "meets_time_requirement": total_duration >= self.MINIMUM_COURSE_TIME
        }
        
        # Use the declared module durations for compliance check (this is what's enforced)
        if total_duration < self.MINIMUM_COURSE_TIME:
            issue = f"Course total duration {total_duration} minutes is below required {self.MINIMUM_COURSE_TIME} minutes"
            self._add_issue("total_time", issue, "critical")
        else:
            logger.info(f"✅ Total time validation passed: {total_duration} minutes (declared) with {calculated_content_minutes:.1f} minutes content")
    
    
    def _validate_individual_modules(self):
        """Validate each module for IPIRP compliance"""
        for i, module in enumerate(COURSE_MODULES):
            module_id = module.get("id", f"module_{i+1}")
            module_issues = []
            
            # Validate module structure
            required_fields = ["id", "title", "duration", "content"]
            for field in required_fields:
                if field not in module:
                    module_issues.append(f"Missing required field: {field}")
            
            # Validate content sections
            if "content" in module:
                if "sections" not in module["content"]:
                    module_issues.append("Missing content sections")
                else:
                    section_issues = self._validate_content_sections(module["content"]["sections"])
                    module_issues.extend(section_issues)
            
            # Validate videos (IPIRP requirement)
            if "videos" not in module or not module["videos"]:
                module_issues.append("Missing required videos for IPIRP compliance")
            else:
                video_issues = self._validate_videos(module["videos"])
                module_issues.extend(video_issues)
            
            # Validate charts (IPIRP requirement)
            if "charts" not in module or not module["charts"]:
                module_issues.append("Missing required charts for IPIRP compliance")
            else:
                chart_issues = self._validate_charts(module["charts"])
                module_issues.extend(chart_issues)
            
            # Validate quiz
            if "quiz" not in module:
                module_issues.append("Missing quiz section")
            else:
                quiz_issues = self._validate_quiz(module["quiz"])
                module_issues.extend(quiz_issues)
            
            # Store module compliance results
            self.validation_results["module_compliance"][module_id] = {
                "compliant": len(module_issues) == 0,
                "issues": module_issues,
                "issue_count": len(module_issues)
            }
            
            # Add to overall issues
            for issue in module_issues:
                self._add_issue("module", f"Module {module_id}: {issue}", "high")
            
            if len(module_issues) == 0:
                logger.info(f"✅ Module {module_id} validation passed")
            else:
                logger.warning(f"❌ Module {module_id} has {len(module_issues)} issues")
    
    def _validate_content_sections(self, sections: List[Dict]) -> List[str]:
        """Validate content sections for reading time accuracy"""
        issues = []
        
        for i, section in enumerate(sections):
            section_num = i + 1
            
            # Check required fields
            if "content" not in section:
                issues.append(f"Section {section_num}: Missing content")
                continue
                
            # Validate word count and reading time
            content = section.get("content", "")
            word_count = section.get("wordCount", 0)
            reading_time_seconds = section.get("readingTimeSeconds", 0)
            
            # Calculate actual word count
            actual_word_count = len(content.split())
            
            # Validate word count accuracy (allow 5% tolerance)
            if abs(actual_word_count - word_count) > actual_word_count * 0.05:
                issues.append(f"Section {section_num}: Word count mismatch - declared: {word_count}, actual: {actual_word_count}")
            
            # Validate reading time calculation (250 WPM)
            expected_reading_seconds = (actual_word_count / self.READING_SPEED_WPM) * 60
            if abs(reading_time_seconds - expected_reading_seconds) > 5:  # 5-second tolerance
                issues.append(f"Section {section_num}: Reading time inaccurate - expected: {expected_reading_seconds:.0f}s, declared: {reading_time_seconds}s")
        
        return issues
    
    def _validate_videos(self, videos: List[Dict]) -> List[str]:
        """Validate video requirements"""
        issues = []
        
        for i, video in enumerate(videos):
            video_num = i + 1
            required_fields = ["id", "title", "duration", "description"]
            
            for field in required_fields:
                if field not in video:
                    issues.append(f"Video {video_num}: Missing {field}")
            
            # Validate duration is reasonable (30 seconds to 10 minutes)
            duration = video.get("duration", 0)
            if duration < 30 or duration > 600:
                issues.append(f"Video {video_num}: Duration {duration}s is outside reasonable range (30-600s)")
        
        return issues
    
    def _validate_charts(self, charts: List[Dict]) -> List[str]:
        """Validate chart requirements"""
        issues = []
        
        for i, chart in enumerate(charts):
            chart_num = i + 1
            required_fields = ["id", "title", "minViewTime"]
            
            for field in required_fields:
                if field not in chart:
                    issues.append(f"Chart {chart_num}: Missing {field}")
            
            # Validate minimum view time is reasonable (15-120 seconds)
            min_view_time = chart.get("minViewTime", 0)
            if min_view_time < 15 or min_view_time > 120:
                issues.append(f"Chart {chart_num}: minViewTime {min_view_time}s is outside reasonable range (15-120s)")
        
        return issues
    
    def _validate_quiz(self, quiz: Dict) -> List[str]:
        """Validate quiz structure and content"""
        issues = []
        
        if "questions" not in quiz:
            issues.append("Missing questions array")
            return issues
        
        questions = quiz["questions"]
        if len(questions) < 2:
            issues.append(f"Quiz has only {len(questions)} questions, minimum 2 required")
        
        for i, question in enumerate(questions):
            q_num = i + 1
            required_fields = ["id", "question", "options", "correctAnswer", "explanation"]
            
            for field in required_fields:
                if field not in question:
                    issues.append(f"Question {q_num}: Missing {field}")
            
            # Validate options
            options = question.get("options", [])
            if len(options) < 2:
                issues.append(f"Question {q_num}: Need at least 2 options")
            
            # Validate correct answer index
            correct_answer = question.get("correctAnswer", -1)
            if correct_answer < 0 or correct_answer >= len(options):
                issues.append(f"Question {q_num}: Invalid correctAnswer index {correct_answer}")
        
        return issues
    
    def _validate_final_exam(self):
        """Validate final exam compliance"""
        exam_issues = []
        
        # Check exam structure
        if not FINAL_EXAM:
            exam_issues.append("Final exam is missing")
            self._add_issue("exam", "Final exam is missing", "critical")
            return
        
        # Validate passing score
        passing_score = FINAL_EXAM.get("passingScore", 0)
        if passing_score != self.REQUIRED_PASSING_SCORE:
            exam_issues.append(f"Passing score is {passing_score}%, required {self.REQUIRED_PASSING_SCORE}%")
        
        # Validate question count (minimum 10 for IPIRP)
        questions = FINAL_EXAM.get("questions", [])
        if len(questions) < 10:
            exam_issues.append(f"Final exam has {len(questions)} questions, minimum 10 required")
        
        # Validate question structure
        for i, question in enumerate(questions):
            q_num = i + 1
            required_fields = ["id", "question", "options", "correctAnswer"]
            
            for field in required_fields:
                if field not in question:
                    exam_issues.append(f"Exam question {q_num}: Missing {field}")
        
        self.validation_results["exam_compliance"] = {
            "compliant": len(exam_issues) == 0,
            "issues": exam_issues,
            "question_count": len(questions),
            "passing_score": passing_score
        }
        
        for issue in exam_issues:
            self._add_issue("exam", issue, "high")
        
        if len(exam_issues) == 0:
            logger.info("✅ Final exam validation passed")
        else:
            logger.warning(f"❌ Final exam has {len(exam_issues)} issues")
    
    def _validate_course_requirements(self):
        """Validate overall course requirements"""
        req_issues = []
        
        if not COURSE_REQUIREMENTS:
            req_issues.append("Course requirements configuration is missing")
        else:
            # Validate key requirements
            if COURSE_REQUIREMENTS.get("minimumTime", 0) != self.MINIMUM_COURSE_TIME:
                req_issues.append(f"Minimum time requirement mismatch")
            
            if COURSE_REQUIREMENTS.get("totalModules", 0) != self.REQUIRED_MODULES:
                req_issues.append(f"Total modules requirement mismatch")
            
            if COURSE_REQUIREMENTS.get("passingScore", 0) != self.REQUIRED_PASSING_SCORE:
                req_issues.append(f"Passing score requirement mismatch")
        
        self.validation_results["content_compliance"] = {
            "compliant": len(req_issues) == 0,
            "issues": req_issues
        }
        
        for issue in req_issues:
            self._add_issue("requirements", issue, "medium")
        
        if len(req_issues) == 0:
            logger.info("✅ Course requirements validation passed")
    
    def _add_issue(self, category: str, description: str, severity: str):
        """Add an issue to the validation results"""
        self.validation_results["detailed_issues"].append({
            "category": category,
            "description": description,
            "severity": severity
        })
        self.validation_results["total_issues"] += 1
    
    def get_compliance_summary(self) -> str:
        """Generate a human-readable compliance summary"""
        if not self.validation_results:
            return "No validation has been performed yet."
        
        summary = []
        summary.append("=" * 60)
        summary.append("NYS IPIRP COMPLIANCE VALIDATION SUMMARY")
        summary.append("=" * 60)
        
        if self.validation_results["overall_compliant"]:
            summary.append("✅ OVERALL STATUS: FULLY COMPLIANT")
        else:
            summary.append(f"❌ OVERALL STATUS: {self.validation_results['total_issues']} ISSUES FOUND")
        
        summary.append("")
        
        # Time compliance
        time_comp = self.validation_results.get("time_compliance", {})
        if time_comp:
            summary.append(f"⏰ TIME COMPLIANCE:")
            summary.append(f"   Required: {time_comp.get('required_minutes', 0)} minutes")
            summary.append(f"   Declared total: {time_comp.get('declared_total_duration', 0)} minutes")
            summary.append(f"   Content time: {time_comp.get('content_minutes', 0)} minutes")
            summary.append(f"   - Reading: {time_comp.get('reading_time_seconds', 0)/60:.1f} minutes")
            summary.append(f"   - Videos: {time_comp.get('video_time_seconds', 0)/60:.1f} minutes")
            summary.append(f"   - Charts: {time_comp.get('chart_time_seconds', 0)/60:.1f} minutes")
            meets_req = "✅" if time_comp.get('meets_time_requirement', False) else "❌"
            summary.append(f"   {meets_req} Meets requirement: {time_comp.get('meets_time_requirement', False)}")
            summary.append("")
        
        # Module compliance
        module_comp = self.validation_results.get("module_compliance", {})
        if module_comp:
            summary.append("📚 MODULE COMPLIANCE:")
            for module_id, data in module_comp.items():
                status = "✅" if data["compliant"] else "❌"
                summary.append(f"   {status} {module_id}: {data['issue_count']} issues")
            summary.append("")
        
        # Issues by severity
        issues = self.validation_results.get("detailed_issues", [])
        if issues:
            summary.append("🔍 DETAILED ISSUES:")
            for severity in ["critical", "high", "medium", "low"]:
                severity_issues = [i for i in issues if i["severity"] == severity]
                if severity_issues:
                    summary.append(f"   {severity.upper()}:")
                    for issue in severity_issues:
                        summary.append(f"     - {issue['description']}")
            summary.append("")
        
        summary.append("=" * 60)
        
        return "\n".join(summary)

# Utility functions for easy access
def validate_course_compliance() -> Dict[str, Any]:
    """Quick validation function"""
    validator = CourseComplianceValidator()
    return validator.validate_full_course()

def get_compliance_report() -> str:
    """Get a formatted compliance report"""
    validator = CourseComplianceValidator()
    validator.validate_full_course()
    return validator.get_compliance_summary()

if __name__ == "__main__":
    # Run validation when script is executed directly
    print("Running NYS IPIRP Compliance Validation...")
    print(get_compliance_report())