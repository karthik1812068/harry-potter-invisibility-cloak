#!/usr/bin/env python3
"""
Test script to verify all dependencies are properly installed
for the Harry Potter Invisibility Cloak project.
"""

def test_dependencies():
    """Test if all required dependencies are available"""
    print("🌟 Testing Harry Potter Invisibility Cloak Dependencies 🌟")
    print("=" * 60)
    
    # Test OpenCV
    try:
        import cv2
        print(f"✅ OpenCV version: {cv2.__version__}")
    except ImportError:
        print("❌ OpenCV not found. Install with: pip install opencv-python")
        return False
    
    # Test NumPy
    try:
        import numpy as np
        print(f"✅ NumPy version: {np.__version__}")
    except ImportError:
        print("❌ NumPy not found. Install with: pip install numpy")
        return False
    
    # Test PIL/Pillow
    try:
        from PIL import Image, ImageTk
        print(f"✅ PIL/Pillow version: {Image.__version__}")
    except ImportError:
        print("❌ PIL/Pillow not found. Install with: pip install Pillow")
        return False
    
    # Test tkinter (usually comes with Python)
    try:
        import tkinter as tk
        print("✅ tkinter available")
    except ImportError:
        print("❌ tkinter not found. This is usually included with Python installation.")
        return False
    
    # Test camera access
    print("\n🔍 Testing camera access...")
    try:
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            print("✅ Camera access successful")
            ret, frame = cap.read()
            if ret:
                print(f"✅ Camera resolution: {frame.shape[1]}x{frame.shape[0]}")
            else:
                print("⚠️  Camera opened but couldn't read frame")
            cap.release()
        else:
            print("⚠️  Camera access failed (may be in use by another application)")
    except Exception as e:
        print(f"⚠️  Camera test error: {e}")
    
    print("\n🎯 All core dependencies are available!")
    print("You can now run the invisibility cloak application.")
    return True

def show_usage_instructions():
    """Show how to run the application"""
    print("\n" + "=" * 60)
    print("🚀 HOW TO RUN THE INVISIBILITY CLOAK 🚀")
    print("=" * 60)
    print("1. GUI Version (Recommended):")
    print("   python invisibility_cloak_gui.py")
    print("\n2. Simple Command-Line Version:")
    print("   python simple_cloak.py")
    print("\n3. Advanced Version:")
    print("   python invisibility_cloak.py")
    print("\n" + "=" * 60)

if __name__ == "__main__":
    if test_dependencies():
        show_usage_instructions()
    else:
        print("\n❌ Please install missing dependencies and try again.")
        print("Run: pip install -r requirements.txt")


