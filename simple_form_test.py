#!/usr/bin/env python3
"""
Simple Form Input Test
Tests that form inputs are properly saved and retrieved with the same values
"""

import json
import os
import sys
from datetime import datetime

# Add the api directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'api'))

from api.utils.storage import JSONStorage


def test_basic_form_inputs():
    """Test basic form input types"""
    print("🧪 Testing Basic Form Inputs...")
    
    storage = JSONStorage("test_data")
    
    # Test data representing form inputs
    form_data = {
        "text_input": "John Doe",
        "email_input": "john.doe@example.com",
        "number_input": 25,
        "checkbox_input": True,
        "radio_input": "option2",
        "select_input": "Sydney",
        "textarea_input": "This is a long text input with multiple lines.\nIt should preserve line breaks.",
        "date_input": "2024-01-15",
        "time_input": "14:30",
        "password_input": "secretpassword123",
        "url_input": "https://www.example.com",
        "tel_input": "+61 400 123 456"
    }
    
    try:
        # Save the form data
        print("💾 Saving form data...")
        storage.save_config(form_data)
        
        # Retrieve the form data
        print("📖 Retrieving form data...")
        retrieved_data = storage.load_config()
        
        # Compare the data
        print("🔍 Comparing data...")
        if retrieved_data == form_data:
            print("✅ SUCCESS: Form data saved and retrieved correctly!")
            print(f"   Original: {form_data}")
            print(f"   Retrieved: {retrieved_data}")
            return True
        else:
            print("❌ FAILED: Data mismatch!")
            print(f"   Original: {form_data}")
            print(f"   Retrieved: {retrieved_data}")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False


def test_complex_form_inputs():
    """Test complex form input types (arrays, objects)"""
    print("\n🧪 Testing Complex Form Inputs...")
    
    storage = JSONStorage("test_data")
    
    # Test complex form data
    complex_form_data = {
        "multiple_checkboxes": ["option1", "option3", "option5"],
        "file_upload": {
            "filename": "resume.pdf",
            "size": 1024000,
            "type": "application/pdf"
        },
        "address": {
            "street": "123 Main Street",
            "city": "Sydney",
            "state": "NSW",
            "postcode": "2000",
            "country": "Australia"
        },
        "skills": [
            {"name": "Python", "level": "Expert"},
            {"name": "JavaScript", "level": "Intermediate"},
            {"name": "React", "level": "Beginner"}
        ],
        "preferences": {
            "remote_work": True,
            "salary_range": [80000, 120000],
            "work_hours": "9-5"
        }
    }
    
    try:
        # Save the complex form data
        print("💾 Saving complex form data...")
        storage.save_config({"complex": complex_form_data})
        
        # Retrieve the complex form data
        print("📖 Retrieving complex form data...")
        retrieved_data = storage.load_config()
        retrieved_complex = retrieved_data.get("complex", {})
        
        # Compare the data
        print("🔍 Comparing complex data...")
        if retrieved_complex == complex_form_data:
            print("✅ SUCCESS: Complex form data saved and retrieved correctly!")
            return True
        else:
            print("❌ FAILED: Complex data mismatch!")
            print(f"   Original: {complex_form_data}")
            print(f"   Retrieved: {retrieved_complex}")
            return False
            
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False


def test_form_validation():
    """Test form validation scenarios"""
    print("\n🧪 Testing Form Validation...")
    
    storage = JSONStorage("test_data")
    
    # Test cases
    test_cases = [
        {
            "name": "Empty Form",
            "data": {}
        },
        {
            "name": "Null Values",
            "data": {
                "text": None,
                "number": None,
                "boolean": None
            }
        },
        {
            "name": "Special Characters",
            "data": {
                "text": "Hello 世界! @#$%^&*()_+-=[]{}|;':\",./<>?",
                "email": "test+tag@example.com",
                "phone": "+61 (02) 1234-5678"
            }
        },
        {
            "name": "Very Long Text",
            "data": {
                "long_text": "A" * 10000,  # 10KB of text
                "description": "This is a very long description that should be handled properly by the form system."
            }
        }
    ]
    
    passed_tests = 0
    
    for test_case in test_cases:
        try:
            print(f"   Testing: {test_case['name']}")
            
            # Save test data
            storage.save_config({test_case['name']: test_case['data']})
            
            # Retrieve test data
            retrieved_data = storage.load_config()
            retrieved_test = retrieved_data.get(test_case['name'], {})
            
            # Compare
            if retrieved_test == test_case['data']:
                print(f"   ✅ {test_case['name']}: PASSED")
                passed_tests += 1
            else:
                print(f"   ❌ {test_case['name']}: FAILED")
                
        except Exception as e:
            print(f"   ❌ {test_case['name']}: ERROR - {e}")
    
    print(f"   📊 Validation Tests: {passed_tests}/{len(test_cases)} passed")
    return passed_tests == len(test_cases)


def test_form_persistence():
    """Test that form data persists across multiple saves"""
    print("\n🧪 Testing Form Persistence...")
    
    storage = JSONStorage("test_data")
    
    # Initial form data
    initial_data = {
        "name": "Initial Name",
        "email": "initial@example.com",
        "preferences": ["option1"]
    }
    
    try:
        # Save initial data
        print("💾 Saving initial form data...")
        storage.save_config(initial_data)
        
        # Modify and save multiple times
        for i in range(3):
            modified_data = initial_data.copy()
            modified_data["name"] = f"Modified Name {i+1}"
            modified_data["email"] = f"modified{i+1}@example.com"
            modified_data["preferences"].append(f"option{i+2}")
            
            print(f"💾 Saving modified data (iteration {i+1})...")
            storage.save_config(modified_data)
            
            # Verify the data was saved correctly
            retrieved_data = storage.load_config()
            if retrieved_data == modified_data:
                print(f"   ✅ Iteration {i+1}: Data saved correctly")
            else:
                print(f"   ❌ Iteration {i+1}: Data mismatch")
                return False
        
        print("✅ SUCCESS: Form data persists correctly across multiple saves!")
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {e}")
        return False


def cleanup_test_data():
    """Clean up test data"""
    try:
        import shutil
        if os.path.exists("test_data"):
            shutil.rmtree("test_data")
            print("🧹 Test data cleaned up")
    except Exception as e:
        print(f"⚠️  Cleanup warning: {e}")


def main():
    """Main test function"""
    print("🧪 SIMPLE FORM INPUT TEST")
    print("=" * 40)
    
    results = []
    
    # Run all tests
    results.append(test_basic_form_inputs())
    results.append(test_complex_form_inputs())
    results.append(test_form_validation())
    results.append(test_form_persistence())
    
    # Summary
    print("\n" + "=" * 40)
    print("📊 TEST SUMMARY")
    print("=" * 40)
    
    passed = sum(results)
    total = len(results)
    
    print(f"✅ Passed: {passed}/{total}")
    print(f"❌ Failed: {total - passed}/{total}")
    print(f"📊 Success Rate: {(passed/total)*100:.1f}%")
    
    if passed == total:
        print("\n🎉 All tests passed! Form inputs are working correctly.")
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the issues above.")
    
    # Cleanup
    cleanup = input("\n🧹 Clean up test data? (y/n): ").lower().strip()
    if cleanup in ['y', 'yes']:
        cleanup_test_data()


if __name__ == "__main__":
    main() 