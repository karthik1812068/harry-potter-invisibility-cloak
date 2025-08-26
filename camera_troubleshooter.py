#!/usr/bin/env python3
"""
Camera Troubleshooter for Harry Potter Invisibility Cloak
This script helps diagnose and fix common camera issues on Windows.
"""

import cv2
import time
import sys

def test_camera_backends():
    """Test different camera backends"""
    print("🔍 Testing different camera backends...")
    
    backends = [
        (cv2.CAP_DSHOW, "DirectShow (Windows)"),
        (cv2.CAP_MSMF, "Media Foundation (Windows)"),
        (cv2.CAP_ANY, "Auto-detect"),
        (cv2.CAP_FFMPEG, "FFmpeg"),
        (cv2.CAP_GSTREAMER, "GStreamer")
    ]
    
    working_backends = []
    
    for backend, name in backends:
        try:
            print(f"  Testing {name}...", end=" ")
            cap = cv2.VideoCapture(0, backend)
            if cap.isOpened():
                print("✅ Working")
                working_backends.append((backend, name))
                cap.release()
            else:
                print("❌ Failed")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    return working_backends

def test_camera_indices():
    """Test different camera indices"""
    print("\n🔍 Testing different camera indices...")
    
    working_cameras = []
    
    for index in range(5):  # Test indices 0-4
        try:
            print(f"  Testing camera index {index}...", end=" ")
            cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)
            if cap.isOpened():
                print("✅ Working")
                working_cameras.append(index)
                cap.release()
            else:
                print("❌ Failed")
        except Exception as e:
            print(f"❌ Error: {e}")
    
    return working_cameras

def test_camera_properties():
    """Test camera properties and settings"""
    print("\n🔍 Testing camera properties...")
    
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("❌ Cannot open camera for property testing")
        return False
    
    properties = [
        (cv2.CAP_PROP_FRAME_WIDTH, "Frame Width"),
        (cv2.CAP_PROP_FRAME_HEIGHT, "Frame Height"),
        (cv2.CAP_PROP_FPS, "FPS"),
        (cv2.CAP_PROP_BUFFERSIZE, "Buffer Size"),
        (cv2.CAP_PROP_AUTOFOCUS, "Auto Focus"),
        (cv2.CAP_PROP_BRIGHTNESS, "Brightness"),
        (cv2.CAP_PROP_CONTRAST, "Contrast")
    ]
    
    for prop, name in properties:
        try:
            value = cap.get(prop)
            print(f"  {name}: {value}")
        except Exception as e:
            print(f"  {name}: Error - {e}")
    
    cap.release()
    return True

def test_frame_capture():
    """Test actual frame capture"""
    print("\n🔍 Testing frame capture...")
    
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("❌ Cannot open camera for frame testing")
        return False
    
    # Set some properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
    print("  Attempting to capture frames...")
    
    successful_frames = 0
    total_attempts = 10
    
    for i in range(total_attempts):
        ret, frame = cap.read()
        if ret:
            successful_frames += 1
            print(f"    Frame {i+1}: ✅ Success ({frame.shape})")
        else:
            print(f"    Frame {i+1}: ❌ Failed")
        
        time.sleep(0.1)
    
    success_rate = (successful_frames / total_attempts) * 100
    print(f"  Success rate: {successful_frames}/{total_attempts} ({success_rate:.1f}%)")
    
    cap.release()
    return success_rate > 50

def check_windows_camera_permissions():
    """Check Windows camera permissions"""
    print("\n🔍 Checking Windows camera permissions...")
    
    try:
        import subprocess
        result = subprocess.run(['powershell', 'Get-AppxPackage | Where-Object {$_.Name -like "*Camera*"}'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0 and result.stdout.strip():
            print("✅ Camera apps found")
            print("  Make sure camera permissions are enabled in Windows Settings > Privacy > Camera")
        else:
            print("⚠️  No camera apps found")
            
    except Exception as e:
        print(f"⚠️  Could not check camera permissions: {e}")
    
    print("  💡 To check camera permissions:")
    print("     1. Press Win + I to open Settings")
    print("     2. Go to Privacy & Security > Camera")
    print("     3. Make sure 'Camera access' is turned On")
    print("     4. Check that apps have permission to access camera")

def provide_solutions():
    """Provide solutions for common camera issues"""
    print("\n🔧 Common Solutions:")
    print("  1. Close other applications using the camera (Zoom, Teams, etc.)")
    print("  2. Restart your computer")
    print("  3. Update camera drivers")
    print("  4. Check Windows camera permissions")
    print("  5. Try different USB ports (for external cameras)")
    print("  6. Disable and re-enable camera in Device Manager")
    print("  7. Run Windows Camera app to test camera functionality")

def main():
    """Main troubleshooting function"""
    print("🪄✨ Camera Troubleshooter for Harry Potter Invisibility Cloak ✨🪄")
    print("=" * 70)
    
    print("This script will help diagnose camera issues on your system.")
    print("Make sure no other applications are using the camera.\n")
    
    # Test different aspects
    working_backends = test_camera_backends()
    working_cameras = test_camera_indices()
    properties_ok = test_camera_properties()
    frame_capture_ok = test_frame_capture()
    check_windows_camera_permissions()
    
    # Summary
    print("\n" + "=" * 70)
    print("📊 Troubleshooting Summary:")
    print(f"  Working backends: {len(working_backends)}")
    print(f"  Working cameras: {len(working_cameras)}")
    print(f"  Properties test: {'✅ Pass' if properties_ok else '❌ Fail'}")
    print(f"  Frame capture: {'✅ Pass' if frame_capture_ok else '❌ Fail'}")
    
    if working_backends and working_cameras and frame_capture_ok:
        print("\n🎉 Camera appears to be working correctly!")
        print("   You should be able to run the invisibility cloak.")
        
        # Show recommended settings
        print("\n💡 Recommended camera settings:")
        best_backend = working_backends[0]
        best_camera = working_cameras[0]
        print(f"   Backend: {best_backend[1]} ({best_backend[0]})")
        print(f"   Camera index: {best_camera}")
        
    else:
        print("\n⚠️  Camera has issues that need to be resolved.")
        provide_solutions()
    
    print("\n✨ Happy troubleshooting! ✨")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTroubleshooting interrupted by user.")
    except Exception as e:
        print(f"\n\nAn error occurred during troubleshooting: {e}")
        provide_solutions() 