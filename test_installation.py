#!/usr/bin/env python3
"""
Test script to verify that all required packages are properly installed
and the system is ready to run the Harry Potter Invisibility Cloak.
"""

def test_opencv():
    """Test OpenCV installation and basic functionality"""
    try:
        import cv2
        print(f"✅ OpenCV version: {cv2.__version__}")
        
        # Test basic OpenCV functionality
        import numpy as np
        test_image = np.zeros((100, 100, 3), dtype=np.uint8)
        test_image[:] = (255, 0, 0)  # Blue image
        
        # Test color space conversion
        hsv_image = cv2.cvtColor(test_image, cv2.COLOR_BGR2HSV)
        print("✅ OpenCV color space conversion working")
        
        # Test morphological operations
        kernel = np.ones((5, 5), np.uint8)
        processed = cv2.morphologyEx(test_image[:,:,0], cv2.MORPH_OPEN, kernel)
        print("✅ OpenCV morphological operations working")
        
        return True
        
    except ImportError as e:
        print(f"❌ OpenCV import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ OpenCV test failed: {e}")
        return False

def test_numpy():
    """Test NumPy installation and basic functionality"""
    try:
        import numpy as np
        print(f"✅ NumPy version: {np.__version__}")
        
        # Test basic NumPy operations
        test_array = np.array([1, 2, 3, 4, 5])
        result = np.sum(test_array)
        if result == 15:
            print("✅ NumPy basic operations working")
        else:
            print("❌ NumPy basic operations failed")
            return False
            
        return True
        
    except ImportError as e:
        print(f"❌ NumPy import failed: {e}")
        return False
    except Exception as e:
        print(f"❌ NumPy test failed: {e}")
        return False

def test_camera_access():
    """Test if camera can be accessed"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        
        if cap.isOpened():
            print("✅ Camera access successful")
            cap.release()
            return True
        else:
            print("⚠️  Camera not accessible (this is normal if no webcam is connected)")
            return True  # Don't fail the test for this
            
    except Exception as e:
        print(f"⚠️  Camera test failed: {e}")
        return True  # Don't fail the test for this

def test_system_info():
    """Display system information"""
    import sys
    import platform
    
    print("\n📋 System Information:")
    print(f"Python version: {sys.version}")
    print(f"Platform: {platform.platform()}")
    print(f"Architecture: {platform.architecture()}")
    
    if platform.system() == "Windows":
        print("OS: Windows")
    elif platform.system() == "Darwin":
        print("OS: macOS")
    elif platform.system() == "Linux":
        print("OS: Linux")
    else:
        print(f"OS: {platform.system()}")

def main():
    """Run all tests"""
    print("🪄✨ Testing Harry Potter Invisibility Cloak Installation ✨🪄")
    print("=" * 60)
    
    tests_passed = 0
    total_tests = 3
    
    # Test OpenCV
    print("\n🔍 Testing OpenCV...")
    if test_opencv():
        tests_passed += 1
    
    # Test NumPy
    print("\n🔍 Testing NumPy...")
    if test_numpy():
        tests_passed += 1
    
    # Test camera access
    print("\n🔍 Testing camera access...")
    if test_camera_access():
        tests_passed += 1
    
    # Display system info
    test_system_info()
    
    # Summary
    print("\n" + "=" * 60)
    print(f"📊 Test Results: {tests_passed}/{total_tests} tests passed")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! Your system is ready for magic!")
        print("\n🚀 You can now run:")
        print("   python invisibility_cloak.py          # Basic version")
        print("   python invisibility_cloak_gui.py      # Advanced version with GUI")
    else:
        print("⚠️  Some tests failed. Please check the error messages above.")
        print("\n💡 Troubleshooting tips:")
        print("   1. Make sure you have Python 3.7+ installed")
        print("   2. Run: pip install -r requirements.txt")
        print("   3. Check if your webcam is properly connected")
        print("   4. Ensure no other application is using the camera")
    
    print("\n✨ Happy coding and may the magic be with you! ✨")

if __name__ == "__main__":
    main() 
