#!/usr/bin/env python3
"""
Test script for Vertex AI integration
This script tests the Vertex AI chatbot functionality without running the full Streamlit app
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_vertex_ai_imports():
    """Test if Vertex AI dependencies can be imported"""
    try:
        import vertexai
        from vertexai.generative_models import GenerativeModel
        print("✅ Vertex AI imports successful")
        return True
    except ImportError as e:
        print(f"❌ Vertex AI import failed: {e}")
        return False

def test_authentication():
    """Test Vertex AI authentication"""
    try:
        import vertexai
        
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
        location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
        
        if not project_id:
            print("❌ GOOGLE_CLOUD_PROJECT environment variable not set")
            return False
        
        print(f"✅ Project ID found: {project_id}")
        print(f"✅ Location: {location}")
        
        # Try to initialize Vertex AI
        vertexai.init(project=project_id, location=location)
        print("✅ Vertex AI initialization successful")
        return True
        
    except Exception as e:
        print(f"❌ Vertex AI authentication failed: {e}")
        return False

def test_model_access():
    """Test if we can access the Gemini model"""
    try:
        import vertexai
        from vertexai.generative_models import GenerativeModel
        
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
        location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
        
        vertexai.init(project=project_id, location=location)
        
        # Try to create a model instance
        model = GenerativeModel("gemini-2.5-flash")
        print("✅ Model access successful")
        return True
        
    except Exception as e:
        print(f"❌ Model access failed: {e}")
        return False

def test_simple_generation():
    """Test a simple text generation"""
    try:
        import vertexai
        from vertexai.generative_models import GenerativeModel
        
        project_id = os.getenv("GOOGLE_CLOUD_PROJECT")
        location = os.getenv("GOOGLE_CLOUD_LOCATION", "us-central1")
        
        vertexai.init(project=project_id, location=location)
        model = GenerativeModel("gemini-2.5-flash")
        
        # Simple test prompt
        response = model.generate_content("Hello, this is a test. Please respond with 'Test successful'.")
        
        if response.text:
            print(f"✅ Text generation successful: {response.text[:100]}...")
            return True
        else:
            print("❌ No response text generated")
            return False
            
    except Exception as e:
        print(f"❌ Text generation failed: {e}")
        return False

def main():
    """Run all tests"""
    print("🧪 Testing Vertex AI Integration")
    print("=" * 50)
    
    tests = [
        ("Import Test", test_vertex_ai_imports),
        ("Authentication Test", test_authentication),
        ("Model Access Test", test_model_access),
        ("Generation Test", test_simple_generation),
    ]
    
    results = []
    for test_name, test_func in tests:
        print(f"\n🔍 Running {test_name}...")
        result = test_func()
        results.append((test_name, result))
    
    print("\n" + "=" * 50)
    print("📊 Test Results Summary:")
    
    passed = 0
    for test_name, result in results:
        status = "✅ PASS" if result else "❌ FAIL"
        print(f"  {test_name}: {status}")
        if result:
            passed += 1
    
    print(f"\n🎯 Overall: {passed}/{len(tests)} tests passed")
    
    if passed == len(tests):
        print("🎉 All tests passed! Vertex AI integration is working correctly.")
        return 0
    else:
        print("⚠️  Some tests failed. Please check your Vertex AI setup.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
