#!/usr/bin/env python3
"""
Comprehensive Backend API Test Suite for NYS PIRP Defensive Driving Course
Tests all authentication, course, progress, and certificate endpoints
"""

import requests
import json
import time
from datetime import datetime, timedelta
from typing import Dict, Any, Optional
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv('/app/frontend/.env')

# Get backend URL from environment
BACKEND_URL = os.getenv('REACT_APP_BACKEND_URL', 'https://nysdefensive.preview.emergentagent.com')
API_BASE_URL = f"{BACKEND_URL}/api"

class NYSPIRPAPITester:
    def __init__(self):
        self.base_url = API_BASE_URL
        self.session = requests.Session()
        self.auth_token = None
        self.user_id = None
        self.certificate_id = None
        self.test_results = []
        
        # Test user data (realistic data for NYS PIRP course)
        import uuid
        unique_id = str(uuid.uuid4())[:8]
        self.test_user = {
            "email": f"sarah.johnson.{unique_id}@email.com",
            "password": "SecurePass123!",
            "firstName": "Sarah",
            "lastName": "Johnson",
            "phone": "518-555-0123",
            "dateOfBirth": "1990-03-15T00:00:00.000Z"  # 33 years old, meets 18+ requirement
        }
        
        # Underage user for testing age validation
        self.underage_user = {
            "email": f"young.driver.{unique_id}@email.com", 
            "password": "SecurePass123!",
            "firstName": "Young",
            "lastName": "Driver",
            "phone": "518-555-0124",
            "dateOfBirth": "2010-03-15T00:00:00.000Z"  # 13 years old, under 18
        }

    def log_test(self, test_name: str, success: bool, details: str = "", response_data: Any = None):
        """Log test results"""
        result = {
            "test": test_name,
            "success": success,
            "details": details,
            "timestamp": datetime.now().isoformat()
        }
        if response_data:
            result["response"] = response_data
        self.test_results.append(result)
        
        status = "✅ PASS" if success else "❌ FAIL"
        print(f"{status} {test_name}: {details}")

    def make_request(self, method: str, endpoint: str, data: Dict = None, headers: Dict = None) -> requests.Response:
        """Make HTTP request with proper error handling"""
        url = f"{self.base_url}{endpoint}"
        
        # Add auth header if token exists
        if self.auth_token and headers is None:
            headers = {"Authorization": f"Bearer {self.auth_token}"}
        elif self.auth_token and headers:
            headers["Authorization"] = f"Bearer {self.auth_token}"
            
        try:
            if method.upper() == "GET":
                response = self.session.get(url, headers=headers)
            elif method.upper() == "POST":
                response = self.session.post(url, json=data, headers=headers)
            elif method.upper() == "PUT":
                response = self.session.put(url, json=data, headers=headers)
            elif method.upper() == "DELETE":
                response = self.session.delete(url, headers=headers)
            else:
                raise ValueError(f"Unsupported HTTP method: {method}")
                
            return response
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            raise

    def test_api_health(self):
        """Test if API is accessible"""
        try:
            response = self.make_request("GET", "/")
            if response.status_code == 200:
                data = response.json()
                self.log_test("API Health Check", True, f"API is accessible: {data.get('message', 'OK')}")
                return True
            else:
                self.log_test("API Health Check", False, f"API returned status {response.status_code}")
                return False
        except Exception as e:
            self.log_test("API Health Check", False, f"Failed to connect to API: {str(e)}")
            return False

    def test_user_registration_valid(self):
        """Test user registration with valid data"""
        try:
            response = self.make_request("POST", "/auth/register", self.test_user)
            
            if response.status_code == 200:
                data = response.json()
                if "token" in data and "user" in data:
                    self.auth_token = data["token"]
                    self.user_id = data["user"]["id"]
                    self.log_test("User Registration (Valid)", True, 
                                f"User registered successfully. ID: {self.user_id}")
                    return True
                else:
                    self.log_test("User Registration (Valid)", False, 
                                "Missing token or user in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("User Registration (Valid)", False, 
                            f"Registration failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("User Registration (Valid)", False, f"Exception: {str(e)}")
            return False

    def test_user_registration_underage(self):
        """Test user registration with underage user (should fail)"""
        try:
            response = self.make_request("POST", "/auth/register", self.underage_user)
            
            if response.status_code == 400:
                error_data = response.json()
                if "18 or older" in error_data.get("detail", ""):
                    self.log_test("Age Validation (Under 18)", True, 
                                "Correctly rejected underage user")
                    return True
                else:
                    self.log_test("Age Validation (Under 18)", False, 
                                f"Wrong error message: {error_data.get('detail')}")
                    return False
            else:
                self.log_test("Age Validation (Under 18)", False, 
                            f"Should have returned 400, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Age Validation (Under 18)", False, f"Exception: {str(e)}")
            return False

    def test_user_registration_duplicate(self):
        """Test duplicate user registration (should fail)"""
        try:
            response = self.make_request("POST", "/auth/register", self.test_user)
            
            if response.status_code == 400:
                error_data = response.json()
                if "already registered" in error_data.get("detail", ""):
                    self.log_test("Duplicate Registration", True, 
                                "Correctly rejected duplicate email")
                    return True
                else:
                    self.log_test("Duplicate Registration", False, 
                                f"Wrong error message: {error_data.get('detail')}")
                    return False
            else:
                self.log_test("Duplicate Registration", False, 
                            f"Should have returned 400, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Duplicate Registration", False, f"Exception: {str(e)}")
            return False

    def test_user_login_valid(self):
        """Test user login with valid credentials"""
        try:
            login_data = {
                "email": self.test_user["email"],
                "password": self.test_user["password"]
            }
            response = self.make_request("POST", "/auth/login", login_data)
            
            if response.status_code == 200:
                data = response.json()
                if "token" in data and "user" in data:
                    self.auth_token = data["token"]
                    self.log_test("User Login (Valid)", True, 
                                "Login successful with valid credentials")
                    return True
                else:
                    self.log_test("User Login (Valid)", False, 
                                "Missing token or user in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("User Login (Valid)", False, 
                            f"Login failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("User Login (Valid)", False, f"Exception: {str(e)}")
            return False

    def test_user_login_invalid(self):
        """Test user login with invalid credentials"""
        try:
            login_data = {
                "email": self.test_user["email"],
                "password": "WrongPassword123!"
            }
            response = self.make_request("POST", "/auth/login", login_data)
            
            if response.status_code == 401:
                self.log_test("User Login (Invalid)", True, 
                            "Correctly rejected invalid credentials")
                return True
            else:
                self.log_test("User Login (Invalid)", False, 
                            f"Should have returned 401, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("User Login (Invalid)", False, f"Exception: {str(e)}")
            return False

    def test_get_user_profile(self):
        """Test getting user profile (requires authentication)"""
        try:
            response = self.make_request("GET", "/auth/profile")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("email") == self.test_user["email"]:
                    self.log_test("Get User Profile", True, 
                                f"Profile retrieved successfully for {data['email']}")
                    return True
                else:
                    self.log_test("Get User Profile", False, 
                                "Profile data doesn't match expected user")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get User Profile", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get User Profile", False, f"Exception: {str(e)}")
            return False

    def test_get_user_profile_unauthorized(self):
        """Test getting user profile without authentication"""
        try:
            # Temporarily remove auth token
            temp_token = self.auth_token
            self.auth_token = None
            
            response = self.make_request("GET", "/auth/profile")
            
            # Restore auth token
            self.auth_token = temp_token
            
            if response.status_code == 403:
                self.log_test("Get User Profile (Unauthorized)", True, 
                            "Correctly rejected unauthorized request")
                return True
            else:
                self.log_test("Get User Profile (Unauthorized)", False, 
                            f"Should have returned 403, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Get User Profile (Unauthorized)", False, f"Exception: {str(e)}")
            return False

    def test_get_course_modules(self):
        """Test getting course modules"""
        try:
            response = self.make_request("GET", "/courses/modules")
            
            if response.status_code == 200:
                data = response.json()
                modules = data.get("modules", [])
                if len(modules) == 8:  # Should have 8 modules
                    self.log_test("Get Course Modules", True, 
                                f"Retrieved {len(modules)} course modules")
                    return True
                else:
                    self.log_test("Get Course Modules", False, 
                                f"Expected 8 modules, got {len(modules)}")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get Course Modules", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get Course Modules", False, f"Exception: {str(e)}")
            return False

    def test_get_final_exam(self):
        """Test getting final exam questions"""
        try:
            response = self.make_request("GET", "/courses/final-exam")
            
            if response.status_code == 200:
                data = response.json()
                exam = data.get("exam", {})
                questions = exam.get("questions", [])
                if len(questions) == 15:  # Should have 15 questions
                    self.log_test("Get Final Exam", True, 
                                f"Retrieved final exam with {len(questions)} questions")
                    return True
                else:
                    self.log_test("Get Final Exam", False, 
                                f"Expected 15 questions, got {len(questions)}")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get Final Exam", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get Final Exam", False, f"Exception: {str(e)}")
            return False

    def test_get_course_requirements(self):
        """Test getting course requirements"""
        try:
            response = self.make_request("GET", "/courses/requirements")
            
            if response.status_code == 200:
                data = response.json()
                requirements = data.get("requirements", {})
                if requirements.get("minimumTime") == 320:  # 5 hours 20 minutes
                    self.log_test("Get Course Requirements", True, 
                                f"Retrieved course requirements: {requirements.get('minimumTime')} minutes minimum")
                    return True
                else:
                    self.log_test("Get Course Requirements", False, 
                                f"Unexpected minimum time: {requirements.get('minimumTime')}")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get Course Requirements", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get Course Requirements", False, f"Exception: {str(e)}")
            return False

    def test_get_module_quiz(self):
        """Test getting quiz for a specific module"""
        try:
            module_id = 1  # Test with first module
            response = self.make_request("GET", f"/courses/quiz/{module_id}")
            
            if response.status_code == 200:
                data = response.json()
                questions = data.get("questions", [])
                if len(questions) > 0:
                    self.log_test("Get Module Quiz", True, 
                                f"Retrieved quiz for module {module_id} with {len(questions)} questions")
                    return True
                else:
                    self.log_test("Get Module Quiz", False, 
                                "No questions returned for module quiz")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get Module Quiz", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get Module Quiz", False, f"Exception: {str(e)}")
            return False

    def test_get_module_quiz_invalid(self):
        """Test getting quiz for invalid module ID"""
        try:
            module_id = 999  # Invalid module ID
            response = self.make_request("GET", f"/courses/quiz/{module_id}")
            
            if response.status_code == 404:
                self.log_test("Get Module Quiz (Invalid)", True, 
                            "Correctly returned 404 for invalid module ID")
                return True
            else:
                self.log_test("Get Module Quiz (Invalid)", False, 
                            f"Should have returned 404, got {response.status_code}")
                return False
        except Exception as e:
            self.log_test("Get Module Quiz (Invalid)", False, f"Exception: {str(e)}")
            return False

    def test_get_user_progress(self):
        """Test getting user progress"""
        try:
            response = self.make_request("GET", "/user/progress")
            
            if response.status_code == 200:
                data = response.json()
                if "modules" in data and "totalTimeSpent" in data:
                    self.log_test("Get User Progress", True, 
                                f"Retrieved user progress: {data['totalTimeSpent']} minutes spent")
                    return True
                else:
                    self.log_test("Get User Progress", False, 
                                "Missing expected fields in progress response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get User Progress", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get User Progress", False, f"Exception: {str(e)}")
            return False

    def test_update_time_spent(self):
        """Test updating time spent on a module"""
        try:
            time_data = {
                "moduleId": 1,
                "timeSpent": 45  # 45 minutes
            }
            response = self.make_request("POST", "/user/progress/time", time_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success"):
                    self.log_test("Update Time Spent", True, 
                                f"Successfully updated time for module {time_data['moduleId']}")
                    return True
                else:
                    self.log_test("Update Time Spent", False, 
                                "Response did not indicate success")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Update Time Spent", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Update Time Spent", False, f"Exception: {str(e)}")
            return False

    def test_submit_quiz_passing(self):
        """Test submitting quiz with passing score"""
        try:
            # Submit correct answers for module 1 quiz (3 questions, all correct)
            quiz_data = {
                "moduleId": 1,
                "answers": [2, 2, 3],  # Correct answers for module 1
                "timeSpent": 45
            }
            response = self.make_request("POST", "/user/quiz/submit", quiz_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("passed") and data.get("score", 0) >= 80:
                    self.log_test("Submit Quiz (Passing)", True, 
                                f"Quiz passed with score {data['score']}%")
                    return True
                else:
                    self.log_test("Submit Quiz (Passing)", False, 
                                f"Quiz should have passed but got score {data.get('score')}%")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Submit Quiz (Passing)", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Submit Quiz (Passing)", False, f"Exception: {str(e)}")
            return False

    def test_submit_quiz_failing(self):
        """Test submitting quiz with failing score"""
        try:
            # Submit incorrect answers for module 2 quiz
            quiz_data = {
                "moduleId": 2,
                "answers": [0, 0, 0],  # All wrong answers
                "timeSpent": 50
            }
            response = self.make_request("POST", "/user/quiz/submit", quiz_data)
            
            if response.status_code == 200:
                data = response.json()
                if not data.get("passed") and data.get("score", 100) < 80:
                    self.log_test("Submit Quiz (Failing)", True, 
                                f"Quiz correctly failed with score {data['score']}%")
                    return True
                else:
                    self.log_test("Submit Quiz (Failing)", False, 
                                f"Quiz should have failed but got score {data.get('score')}%")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Submit Quiz (Failing)", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Submit Quiz (Failing)", False, f"Exception: {str(e)}")
            return False

    def complete_all_modules(self):
        """Complete all modules with passing scores to enable final exam"""
        try:
            # Complete remaining modules (3-8) with passing scores
            modules_to_complete = [
                (3, [1, 2]),  # Module 3: 2 questions
                (4, [2, 2]),  # Module 4: 2 questions  
                (5, [2, 2]),  # Module 5: 2 questions
                (6, [1, 1]),  # Module 6: 2 questions
                (7, [2, 2]),  # Module 7: 2 questions
                (8, [1, 1])   # Module 8: 2 questions
            ]
            
            for module_id, answers in modules_to_complete:
                # Update time first - spend 50 minutes per module to ensure we meet 320 minute requirement
                time_data = {"moduleId": module_id, "timeSpent": 50}
                self.make_request("POST", "/user/progress/time", time_data)
                
                # Submit quiz
                quiz_data = {
                    "moduleId": module_id,
                    "answers": answers,
                    "timeSpent": 50
                }
                response = self.make_request("POST", "/user/quiz/submit", quiz_data)
                
                if response.status_code != 200:
                    self.log_test("Complete All Modules", False, 
                                f"Failed to complete module {module_id}")
                    return False
            
            self.log_test("Complete All Modules", True, 
                        "Successfully completed all 8 modules")
            return True
            
        except Exception as e:
            self.log_test("Complete All Modules", False, f"Exception: {str(e)}")
            return False

    def test_submit_final_exam_passing(self):
        """Test submitting final exam with passing score"""
        try:
            # Submit correct answers for final exam (need 80% to pass)
            # Correct answers for first 12 questions (80% = 12/15)
            correct_answers = [1, 2, 1, 1, 2, 1, 1, 2, 2, 2, 2, 1, 1, 2, 2]
            
            exam_data = {
                "answers": correct_answers,
                "timeSpent": 30
            }
            response = self.make_request("POST", "/user/final-exam/submit", exam_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("passed") and data.get("score", 0) >= 80:
                    self.certificate_id = data.get("certificateId")
                    self.log_test("Submit Final Exam (Passing)", True, 
                                f"Final exam passed with score {data['score']}%. Certificate ID: {self.certificate_id}")
                    return True
                else:
                    self.log_test("Submit Final Exam (Passing)", False, 
                                f"Final exam should have passed but got score {data.get('score')}%")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Submit Final Exam (Passing)", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Submit Final Exam (Passing)", False, f"Exception: {str(e)}")
            return False

    def test_get_certificate(self):
        """Test getting user certificate"""
        try:
            response = self.make_request("GET", "/certificate/")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("certificateId") and data.get("studentName"):
                    self.log_test("Get Certificate", True, 
                                f"Retrieved certificate for {data['studentName']}")
                    return True
                else:
                    self.log_test("Get Certificate", False, 
                                "Missing certificate data in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Get Certificate", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Get Certificate", False, f"Exception: {str(e)}")
            return False

    def test_download_certificate(self):
        """Test downloading certificate"""
        try:
            if not self.certificate_id:
                self.log_test("Download Certificate", False, "No certificate ID available")
                return False
                
            response = self.make_request("GET", f"/certificate/download/{self.certificate_id}")
            
            if response.status_code == 200:
                content = response.text
                if "CERTIFICATE OF COMPLETION" in content and self.test_user["firstName"] in content:
                    self.log_test("Download Certificate", True, 
                                "Certificate downloaded successfully")
                    return True
                else:
                    self.log_test("Download Certificate", False, 
                                "Certificate content is invalid")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Download Certificate", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Download Certificate", False, f"Exception: {str(e)}")
            return False

    def test_verify_certificate_valid(self):
        """Test verifying a valid certificate"""
        try:
            if not self.certificate_id:
                self.log_test("Verify Certificate (Valid)", False, "No certificate ID available")
                return False
                
            verify_data = {"certificateId": self.certificate_id}
            response = self.make_request("POST", "/certificate/verify", verify_data)
            
            if response.status_code == 200:
                data = response.json()
                if data.get("valid") and data.get("studentInfo"):
                    self.log_test("Verify Certificate (Valid)", True, 
                                f"Certificate verified for {data['studentInfo']}")
                    return True
                else:
                    self.log_test("Verify Certificate (Valid)", False, 
                                "Certificate verification failed")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Verify Certificate (Valid)", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Verify Certificate (Valid)", False, f"Exception: {str(e)}")
            return False

    def test_verify_certificate_invalid(self):
        """Test verifying an invalid certificate"""
        try:
            verify_data = {"certificateId": "INVALID-CERT-ID-123"}
            response = self.make_request("POST", "/certificate/verify", verify_data)
            
            if response.status_code == 200:
                data = response.json()
                if not data.get("valid"):
                    self.log_test("Verify Certificate (Invalid)", True, 
                                "Correctly identified invalid certificate")
                    return True
                else:
                    self.log_test("Verify Certificate (Invalid)", False, 
                                "Should have marked certificate as invalid")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Verify Certificate (Invalid)", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Verify Certificate (Invalid)", False, f"Exception: {str(e)}")
            return False

    # NEW IPIRP COMPLIANCE TESTS
    def test_compliance_validate(self):
        """Test IPIRP compliance validation endpoint"""
        try:
            response = self.make_request("GET", "/compliance/validate")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success") and "validation_results" in data:
                    validation_results = data["validation_results"]
                    overall_compliant = validation_results.get("overall_compliant", False)
                    total_issues = validation_results.get("total_issues", 0)
                    
                    if overall_compliant:
                        self.log_test("IPIRP Compliance Validation", True, 
                                    f"Course is FULLY COMPLIANT with {total_issues} issues")
                    else:
                        self.log_test("IPIRP Compliance Validation", True, 
                                    f"Validation completed - {total_issues} issues found (not fully compliant)")
                    return True
                else:
                    self.log_test("IPIRP Compliance Validation", False, 
                                "Missing validation results in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("IPIRP Compliance Validation", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("IPIRP Compliance Validation", False, f"Exception: {str(e)}")
            return False

    def test_compliance_report(self):
        """Test IPIRP compliance report endpoint"""
        try:
            response = self.make_request("GET", "/compliance/report")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success") and "report" in data:
                    report = data["report"]
                    if "IPIRP COMPLIANCE" in report and "OVERALL STATUS" in report:
                        self.log_test("IPIRP Compliance Report", True, 
                                    "Compliance report generated successfully")
                        return True
                    else:
                        self.log_test("IPIRP Compliance Report", False, 
                                    "Report content appears incomplete")
                        return False
                else:
                    self.log_test("IPIRP Compliance Report", False, 
                                "Missing report in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("IPIRP Compliance Report", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("IPIRP Compliance Report", False, f"Exception: {str(e)}")
            return False

    def test_compliance_summary(self):
        """Test IPIRP compliance summary endpoint"""
        try:
            response = self.make_request("GET", "/compliance/summary")
            
            if response.status_code == 200:
                data = response.json()
                if data.get("success") and "summary" in data:
                    summary = data["summary"]
                    required_fields = ["overall_compliant", "total_issues", "modules_count", 
                                     "compliant_modules", "time_compliance"]
                    
                    missing_fields = [field for field in required_fields if field not in summary]
                    if not missing_fields:
                        overall_compliant = summary.get("overall_compliant", False)
                        modules_count = summary.get("modules_count", 0)
                        compliant_modules = summary.get("compliant_modules", 0)
                        
                        self.log_test("IPIRP Compliance Summary", True, 
                                    f"Summary: {modules_count} modules, {compliant_modules} compliant, overall compliant: {overall_compliant}")
                        return True
                    else:
                        self.log_test("IPIRP Compliance Summary", False, 
                                    f"Missing fields in summary: {missing_fields}")
                        return False
                else:
                    self.log_test("IPIRP Compliance Summary", False, 
                                "Missing summary in response")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("IPIRP Compliance Summary", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("IPIRP Compliance Summary", False, f"Exception: {str(e)}")
            return False

    def test_compliance_unauthorized(self):
        """Test compliance endpoints require authentication"""
        try:
            # Temporarily remove auth token
            temp_token = self.auth_token
            self.auth_token = None
            
            endpoints = ["/compliance/validate", "/compliance/report", "/compliance/summary"]
            all_unauthorized = True
            
            for endpoint in endpoints:
                response = self.make_request("GET", endpoint)
                if response.status_code != 403:
                    all_unauthorized = False
                    break
            
            # Restore auth token
            self.auth_token = temp_token
            
            if all_unauthorized:
                self.log_test("Compliance Endpoints (Unauthorized)", True, 
                            "All compliance endpoints correctly require authentication")
                return True
            else:
                self.log_test("Compliance Endpoints (Unauthorized)", False, 
                            "Some compliance endpoints don't require authentication")
                return False
        except Exception as e:
            self.log_test("Compliance Endpoints (Unauthorized)", False, f"Exception: {str(e)}")
            return False

    def test_course_modules_ipirp_compliance(self):
        """Test course modules for IPIRP compliance features"""
        try:
            response = self.make_request("GET", "/courses/modules")
            
            if response.status_code == 200:
                data = response.json()
                modules = data.get("modules", [])
                
                if len(modules) != 8:
                    self.log_test("Course Modules IPIRP Compliance", False, 
                                f"Expected 8 modules, got {len(modules)}")
                    return False
                
                total_duration = 0
                compliance_issues = []
                
                for module in modules:
                    module_id = module.get("id", "unknown")
                    duration = module.get("duration", 0)
                    total_duration += duration
                    
                    # Check for videos (IPIRP requirement)
                    if "videos" not in module or not module["videos"]:
                        compliance_issues.append(f"Module {module_id}: Missing videos")
                    
                    # Check for charts (IPIRP requirement)  
                    if "charts" not in module or not module["charts"]:
                        compliance_issues.append(f"Module {module_id}: Missing charts")
                    
                    # Check content sections have word counts and reading times
                    if "content" in module and "sections" in module["content"]:
                        for i, section in enumerate(module["content"]["sections"]):
                            if "wordCount" not in section:
                                compliance_issues.append(f"Module {module_id} Section {i+1}: Missing wordCount")
                            if "readingTimeSeconds" not in section:
                                compliance_issues.append(f"Module {module_id} Section {i+1}: Missing readingTimeSeconds")
                
                # Check total duration meets 320-minute requirement
                if total_duration < 320:
                    compliance_issues.append(f"Total course duration {total_duration} minutes is below required 320 minutes")
                
                if not compliance_issues:
                    self.log_test("Course Modules IPIRP Compliance", True, 
                                f"All 8 modules are IPIRP compliant with {total_duration} minutes total duration")
                    return True
                else:
                    self.log_test("Course Modules IPIRP Compliance", False, 
                                f"IPIRP compliance issues found: {'; '.join(compliance_issues[:3])}...")
                    return False
            else:
                error_msg = response.json().get("detail", "Unknown error") if response.content else "No response content"
                self.log_test("Course Modules IPIRP Compliance", False, 
                            f"Failed with status {response.status_code}: {error_msg}")
                return False
        except Exception as e:
            self.log_test("Course Modules IPIRP Compliance", False, f"Exception: {str(e)}")
            return False

    def test_user_progress_race_condition(self):
        """Test for authentication race condition on /api/user/progress endpoint"""
        try:
            # Make multiple rapid requests to simulate race condition
            responses = []
            for i in range(5):
                response = self.make_request("GET", "/user/progress")
                responses.append(response.status_code)
                time.sleep(0.1)  # Small delay between requests
            
            # Check if any requests failed with 403 (authentication issue)
            failed_requests = [status for status in responses if status == 403]
            successful_requests = [status for status in responses if status == 200]
            
            if failed_requests:
                self.log_test("User Progress Race Condition", False, 
                            f"Authentication race condition detected: {len(failed_requests)}/5 requests failed with 403")
                return False
            elif successful_requests:
                self.log_test("User Progress Race Condition", True, 
                            f"No race condition detected: {len(successful_requests)}/5 requests succeeded")
                return True
            else:
                self.log_test("User Progress Race Condition", False, 
                            f"Unexpected response codes: {responses}")
                return False
        except Exception as e:
            self.log_test("User Progress Race Condition", False, f"Exception: {str(e)}")
            return False

    def run_all_tests(self):
        """Run all tests in sequence"""
        print(f"🚀 Starting NYS PIRP Backend API Tests")
        print(f"📍 Testing API at: {self.base_url}")
        print("=" * 80)
        
        # Test sequence
        tests = [
            # Basic connectivity
            self.test_api_health,
            
            # Authentication tests
            self.test_user_registration_valid,
            self.test_user_registration_underage,
            self.test_user_registration_duplicate,
            self.test_user_login_valid,
            self.test_user_login_invalid,
            self.test_get_user_profile,
            self.test_get_user_profile_unauthorized,
            
            # Course content tests
            self.test_get_course_modules,
            self.test_course_modules_ipirp_compliance,  # NEW: IPIRP compliance check
            self.test_get_final_exam,
            self.test_get_course_requirements,
            self.test_get_module_quiz,
            self.test_get_module_quiz_invalid,
            
            # NEW: IPIRP Compliance tests (HIGH PRIORITY)
            self.test_compliance_validate,
            self.test_compliance_report,
            self.test_compliance_summary,
            self.test_compliance_unauthorized,
            
            # Progress tracking tests
            self.test_get_user_progress,
            self.test_user_progress_race_condition,  # NEW: Test race condition issue
            self.test_update_time_spent,
            self.test_submit_quiz_passing,
            self.test_submit_quiz_failing,
            
            # Complete course workflow
            self.complete_all_modules,
            self.test_submit_final_exam_passing,
            
            # Certificate tests
            self.test_get_certificate,
            self.test_download_certificate,
            self.test_verify_certificate_valid,
            self.test_verify_certificate_invalid,
        ]
        
        passed = 0
        failed = 0
        
        for test in tests:
            try:
                if test():
                    passed += 1
                else:
                    failed += 1
            except Exception as e:
                print(f"❌ FAIL {test.__name__}: Unexpected error: {str(e)}")
                failed += 1
            
            # Small delay between tests
            time.sleep(0.5)
        
        # Print summary
        print("=" * 80)
        print(f"📊 TEST SUMMARY")
        print(f"✅ Passed: {passed}")
        print(f"❌ Failed: {failed}")
        print(f"📈 Success Rate: {(passed/(passed+failed)*100):.1f}%")
        
        if failed == 0:
            print("🎉 All tests passed! NYS PIRP Backend API is working correctly.")
        else:
            print(f"⚠️  {failed} test(s) failed. Please review the issues above.")
        
        return failed == 0

def main():
    """Main test execution"""
    tester = NYSPIRPAPITester()
    success = tester.run_all_tests()
    
    # Save detailed results
    with open('/app/backend_test_results.json', 'w') as f:
        json.dump(tester.test_results, f, indent=2, default=str)
    
    print(f"\n📄 Detailed test results saved to: /app/backend_test_results.json")
    
    return 0 if success else 1

if __name__ == "__main__":
    exit(main())