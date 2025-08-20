#!/usr/bin/env python3
"""
Test Program for Form Data Persistence
Tests that form inputs are properly saved and retrieved with the same values
"""

import json
import os
import sys
import time
from datetime import datetime
from typing import Dict, List, Any

# Add the api directory to the path so we can import our modules
sys.path.append(os.path.join(os.path.dirname(__file__), 'api'))

from api.utils.storage import JSONStorage
from api.utils.logging import logger, setup_logging


class FormDataTester:
    """Test class for form data persistence"""
    
    def __init__(self):
        self.storage = JSONStorage("test_data")
        self.test_results = []
        self.passed_tests = 0
        self.failed_tests = 0
    
    def log_test_result(self, test_name: str, passed: bool, message: str = ""):
        """Log test result"""
        status = "✅ PASS" if passed else "❌ FAIL"
        result = {
            "test_name": test_name,
            "passed": passed,
            "message": message,
            "timestamp": datetime.now().isoformat()
        }
        self.test_results.append(result)
        
        if passed:
            self.passed_tests += 1
            print(f"{status} {test_name}: {message}")
        else:
            self.failed_tests += 1
            print(f"{status} {test_name}: {message}")
    
    def test_config_form_data(self):
        """Test configuration form data persistence"""
        print("\n🔧 Testing Configuration Form Data...")
        
        # Test data for configuration form
        config_data = {
            "openai_api_key": "sk-test1234567890abcdef",
            "email": "test@example.com",
            "password": "testpassword123",
            "auto_apply": True,
            "max_applications_per_day": 10,
            "job_search_keywords": ["python", "developer", "software engineer"],
            "location": "Sydney, NSW",
            "salary_range": "80000-120000",
            "remote_work": True,
            "notification_email": "notifications@example.com"
        }
        
        try:
            # Save configuration
            self.storage.save_config(config_data)
            
            # Retrieve configuration
            retrieved_config = self.storage.load_config()
            
            # Compare data
            if retrieved_config == config_data:
                self.log_test_result(
                    "Configuration Form Save/Retrieve",
                    True,
                    "Configuration data saved and retrieved correctly"
                )
            else:
                self.log_test_result(
                    "Configuration Form Save/Retrieve",
                    False,
                    f"Data mismatch. Expected: {config_data}, Got: {retrieved_config}"
                )
                
        except Exception as e:
            self.log_test_result(
                "Configuration Form Save/Retrieve",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_job_preferences_form(self):
        """Test job preferences form data persistence"""
        print("\n💼 Testing Job Preferences Form Data...")
        
        job_preferences = {
            "job_titles": ["Software Engineer", "Python Developer", "Full Stack Developer"],
            "industries": ["Technology", "Finance", "Healthcare"],
            "experience_level": "Mid-level",
            "employment_type": ["Full-time", "Contract"],
            "work_authorization": "Australian Citizen",
            "relocation_willing": True,
            "remote_preference": "Hybrid",
            "salary_expectation": 95000,
            "benefits_required": ["Health Insurance", "Flexible Hours", "Professional Development"],
            "start_date": "2024-01-15"
        }
        
        try:
            # Save job preferences
            self.storage.save_config({"job_preferences": job_preferences})
            
            # Retrieve job preferences
            retrieved_data = self.storage.load_config()
            retrieved_preferences = retrieved_data.get("job_preferences", {})
            
            # Compare data
            if retrieved_preferences == job_preferences:
                self.log_test_result(
                    "Job Preferences Form Save/Retrieve",
                    True,
                    "Job preferences saved and retrieved correctly"
                )
            else:
                self.log_test_result(
                    "Job Preferences Form Save/Retrieve",
                    False,
                    f"Data mismatch. Expected: {job_preferences}, Got: {retrieved_preferences}"
                )
                
        except Exception as e:
            self.log_test_result(
                "Job Preferences Form Save/Retrieve",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_resume_upload_form(self):
        """Test resume upload form data persistence"""
        print("\n📄 Testing Resume Upload Form Data...")
        
        resume_data = {
            "filename": "john_doe_resume.pdf",
            "file_size": 245760,  # 240KB
            "upload_date": datetime.now().isoformat(),
            "file_type": "application/pdf",
            "resume_content": {
                "name": "John Doe",
                "email": "john.doe@email.com",
                "phone": "+61 400 123 456",
                "location": "Sydney, NSW",
                "summary": "Experienced software developer with 5+ years in Python development",
                "skills": ["Python", "JavaScript", "React", "Django", "AWS"],
                "experience": [
                    {
                        "title": "Senior Python Developer",
                        "company": "TechCorp",
                        "duration": "2020-2023",
                        "description": "Led development of web applications using Django and React"
                    }
                ],
                "education": [
                    {
                        "degree": "Bachelor of Computer Science",
                        "institution": "University of Sydney",
                        "year": 2018
                    }
                ]
            }
        }
        
        try:
            # Save resume data
            self.storage.save_config({"resume_data": resume_data})
            
            # Retrieve resume data
            retrieved_data = self.storage.load_config()
            retrieved_resume = retrieved_data.get("resume_data", {})
            
            # Compare data
            if retrieved_resume == resume_data:
                self.log_test_result(
                    "Resume Upload Form Save/Retrieve",
                    True,
                    "Resume data saved and retrieved correctly"
                )
            else:
                self.log_test_result(
                    "Resume Upload Form Save/Retrieve",
                    False,
                    f"Data mismatch. Expected: {resume_data}, Got: {retrieved_resume}"
                )
                
        except Exception as e:
            self.log_test_result(
                "Resume Upload Form Save/Retrieve",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_job_application_form(self):
        """Test job application form data persistence"""
        print("\n📝 Testing Job Application Form Data...")
        
        job_application = {
            "job_id": "SEEK-12345",
            "job_title": "Senior Python Developer",
            "company": "InnovationTech",
            "application_date": datetime.now().isoformat(),
            "cover_letter": "Dear Hiring Manager, I am excited to apply for the Senior Python Developer position...",
            "resume_used": "john_doe_resume.pdf",
            "application_status": "submitted",
            "follow_up_date": "2024-01-20",
            "notes": "Applied through company website, waiting for response",
            "salary_mentioned": 110000,
            "remote_work_discussed": True,
            "interview_scheduled": False
        }
        
        try:
            # Save job application
            applied_jobs = self.storage.load_applied_jobs()
            applied_jobs.append(job_application)
            self.storage.save_applied_jobs(applied_jobs)
            
            # Retrieve job applications
            retrieved_applications = self.storage.load_applied_jobs()
            
            # Find our specific application
            found_application = None
            for app in retrieved_applications:
                if app.get("job_id") == job_application["job_id"]:
                    found_application = app
                    break
            
            # Compare data
            if found_application and found_application == job_application:
                self.log_test_result(
                    "Job Application Form Save/Retrieve",
                    True,
                    "Job application saved and retrieved correctly"
                )
            else:
                self.log_test_result(
                    "Job Application Form Save/Retrieve",
                    False,
                    f"Data mismatch. Expected: {job_application}, Got: {found_application}"
                )
                
        except Exception as e:
            self.log_test_result(
                "Job Application Form Save/Retrieve",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_form_validation(self):
        """Test form data validation"""
        print("\n✅ Testing Form Data Validation...")
        
        # Test empty data handling
        try:
            self.storage.save_config({})
            empty_config = self.storage.load_config()
            
            if empty_config == {}:
                self.log_test_result(
                    "Empty Form Data Handling",
                    True,
                    "Empty form data handled correctly"
                )
            else:
                self.log_test_result(
                    "Empty Form Data Handling",
                    False,
                    f"Empty data not handled correctly. Got: {empty_config}"
                )
        except Exception as e:
            self.log_test_result(
                "Empty Form Data Handling",
                False,
                f"Exception occurred: {str(e)}"
            )
        
        # Test special characters in form data
        special_chars_data = {
            "name": "José María O'Connor-Smith",
            "email": "test+tag@example.com",
            "phone": "+61 (02) 1234-5678",
            "address": "123 Main St, Sydney NSW 2000",
            "notes": "Special chars: !@#$%^&*()_+-=[]{}|;':\",./<>?",
            "unicode_text": "Hello 世界 🌍 Привет мир"
        }
        
        try:
            self.storage.save_config({"special_chars": special_chars_data})
            retrieved_special = self.storage.load_config().get("special_chars", {})
            
            if retrieved_special == special_chars_data:
                self.log_test_result(
                    "Special Characters Handling",
                    True,
                    "Special characters preserved correctly"
                )
            else:
                self.log_test_result(
                    "Special Characters Handling",
                    False,
                    f"Special characters not preserved. Expected: {special_chars_data}, Got: {retrieved_special}"
                )
        except Exception as e:
            self.log_test_result(
                "Special Characters Handling",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_data_integrity(self):
        """Test data integrity across multiple operations"""
        print("\n🔒 Testing Data Integrity...")
        
        original_data = {
            "test_field": "original_value",
            "nested": {
                "level1": {
                    "level2": "deep_value"
                }
            },
            "array": [1, 2, 3, {"nested": "array_value"}]
        }
        
        try:
            # Save data
            self.storage.save_config({"integrity_test": original_data})
            
            # Modify data multiple times
            for i in range(5):
                modified_data = original_data.copy()
                modified_data["test_field"] = f"modified_value_{i}"
                modified_data["nested"]["level1"]["level2"] = f"deep_value_{i}"
                modified_data["array"].append(i)
                
                self.storage.save_config({"integrity_test": modified_data})
                
                # Verify data integrity
                retrieved_data = self.storage.load_config().get("integrity_test", {})
                
                if retrieved_data != modified_data:
                    self.log_test_result(
                        f"Data Integrity Test {i+1}",
                        False,
                        f"Data integrity compromised on iteration {i+1}"
                    )
                    return
            
            self.log_test_result(
                "Data Integrity Test",
                True,
                "Data integrity maintained across multiple operations"
            )
            
        except Exception as e:
            self.log_test_result(
                "Data Integrity Test",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def test_concurrent_access(self):
        """Test concurrent access to form data"""
        print("\n🔄 Testing Concurrent Access...")
        
        import threading
        
        def save_data(thread_id):
            """Thread function to save data"""
            try:
                data = {
                    "thread_id": thread_id,
                    "timestamp": datetime.now().isoformat(),
                    "data": f"data_from_thread_{thread_id}"
                }
                self.storage.save_config({f"thread_{thread_id}": data})
            except Exception as e:
                print(f"Thread {thread_id} error: {e}")
        
        # Create multiple threads
        threads = []
        for i in range(3):
            thread = threading.Thread(target=save_data, args=(i,))
            threads.append(thread)
            thread.start()
        
        # Wait for all threads to complete
        for thread in threads:
            thread.join()
        
        # Verify all data was saved
        try:
            config_data = self.storage.load_config()
            all_threads_saved = all(f"thread_{i}" in config_data for i in range(3))
            
            if all_threads_saved:
                self.log_test_result(
                    "Concurrent Access Test",
                    True,
                    "All threads successfully saved data"
                )
            else:
                self.log_test_result(
                    "Concurrent Access Test",
                    False,
                    "Some threads failed to save data"
                )
        except Exception as e:
            self.log_test_result(
                "Concurrent Access Test",
                False,
                f"Exception occurred: {str(e)}"
            )
    
    def generate_test_report(self):
        """Generate a comprehensive test report"""
        print("\n" + "="*60)
        print("📊 FORM DATA PERSISTENCE TEST REPORT")
        print("="*60)
        
        print(f"\n📈 Test Summary:")
        print(f"   Total Tests: {len(self.test_results)}")
        print(f"   ✅ Passed: {self.passed_tests}")
        print(f"   ❌ Failed: {self.failed_tests}")
        print(f"   📊 Success Rate: {(self.passed_tests/len(self.test_results)*100):.1f}%")
        
        print(f"\n📋 Detailed Results:")
        for result in self.test_results:
            status = "✅ PASS" if result["passed"] else "❌ FAIL"
            print(f"   {status} {result['test_name']}")
            if result["message"]:
                print(f"      └─ {result['message']}")
        
        # Save test results to file
        report_data = {
            "test_summary": {
                "total_tests": len(self.test_results),
                "passed": self.passed_tests,
                "failed": self.failed_tests,
                "success_rate": self.passed_tests/len(self.test_results)*100 if self.test_results else 0
            },
            "test_results": self.test_results,
            "timestamp": datetime.now().isoformat()
        }
        
        with open("test_report.json", "w") as f:
            json.dump(report_data, f, indent=2)
        
        print(f"\n📄 Test report saved to: test_report.json")
        
        if self.failed_tests == 0:
            print(f"\n🎉 All tests passed! Form data persistence is working correctly.")
        else:
            print(f"\n⚠️  {self.failed_tests} test(s) failed. Please review the issues above.")
    
    def cleanup_test_data(self):
        """Clean up test data files"""
        try:
            import shutil
            if os.path.exists("test_data"):
                shutil.rmtree("test_data")
            if os.path.exists("test_report.json"):
                os.remove("test_report.json")
            print("\n🧹 Test data cleaned up successfully")
        except Exception as e:
            print(f"\n⚠️  Cleanup warning: {e}")


def main():
    """Main test execution function"""
    print("🧪 FORM DATA PERSISTENCE TEST SUITE")
    print("="*50)
    
    # Setup logging
    setup_logging()
    
    # Create tester instance
    tester = FormDataTester()
    
    try:
        # Run all tests
        tester.test_config_form_data()
        tester.test_job_preferences_form()
        tester.test_resume_upload_form()
        tester.test_job_application_form()
        tester.test_form_validation()
        tester.test_data_integrity()
        tester.test_concurrent_access()
        
        # Generate report
        tester.generate_test_report()
        
    except KeyboardInterrupt:
        print("\n\n⏹️  Test execution interrupted by user")
    except Exception as e:
        print(f"\n💥 Unexpected error: {e}")
        logger.error(f"Test execution failed: {e}")
    finally:
        # Ask user if they want to cleanup
        try:
            cleanup = input("\n🧹 Clean up test data? (y/n): ").lower().strip()
            if cleanup in ['y', 'yes']:
                tester.cleanup_test_data()
        except:
            pass


if __name__ == "__main__":
    main() 