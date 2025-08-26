#!/usr/bin/env python3
"""
Debug Invisibility - Shows each step of the invisibility effect
"""

import cv2
import numpy as np
import time

def main():
    print("🔍 Debug Invisibility Effect")
    print("=" * 40)
    
    # Initialize camera
    print("Initializing camera...")
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
    
    if not cap.isOpened():
        print("❌ Failed to open camera")
        return
    
    print("✅ Camera opened successfully")
    
    # Set properties
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    cap.set(cv2.CAP_PROP_FPS, 30)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
    
    print("Camera properties set")
    print("Press 'b' to capture background, 'q' to quit")
    print("Press 'r', 'g', 'b' to change colors")
    
    background = None
    frame_count = 0
    current_color = 'red'
    
    # Color ranges
    color_ranges = {
        'red': {'lower': np.array([0, 100, 100]), 'upper': np.array([10, 255, 255])},
        'green': {'lower': np.array([40, 100, 100]), 'upper': np.array([80, 255, 255])},
        'blue': {'lower': np.array([100, 100, 100]), 'upper': np.array([130, 255, 255])}
    }
    
    while True:
        ret, frame = cap.read()
        
        if not ret:
            print("❌ Failed to read frame")
            continue
        
        frame_count += 1
        
        if background is None:
            # Show live camera
            display_frame = frame.copy()
            cv2.putText(display_frame, "Press 'b' to capture background", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, f"Color: {current_color}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
        else:
            # Create mask
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            color_range = color_ranges[current_color]
            mask = cv2.inRange(hsv, color_range['lower'], color_range['upper'])
            
            # Clean up mask
            kernel = np.ones((5, 5), np.uint8)
            mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
            mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
            mask = cv2.GaussianBlur(mask, (5, 5), 0)
            
            # Apply effect
            mask_3d = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
            cloth_region = frame * mask_3d
            background_region = background * (1 - mask_3d)
            result = cloth_region + background_region
            
            display_frame = result.astype(np.uint8)
            
            # Add info
            cv2.putText(display_frame, f"Color: {current_color}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(display_frame, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(display_frame, f"Mask pixels: {np.sum(mask > 0)}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        # Add frame info
        cv2.putText(display_frame, f"Frame: {frame_count}", (10, 120), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        cv2.putText(display_frame, f"Shape: {frame.shape}", (10, 140), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
        
        # Display main frame
        cv2.imshow('Debug Invisibility', display_frame)
        
        # Show mask if available
        if background is not None:
            cv2.imshow('Mask', mask)
            cv2.imshow('Original', frame)
            cv2.imshow('Background', background)
        
        # Handle keys
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('b'):
            background = frame.copy()
            print(f"✅ Background captured! Shape: {background.shape}")
        elif key == ord('r'):
            current_color = 'red'
            print("Changed to red")
        elif key == ord('g'):
            current_color = 'green'
            print("Changed to green")
        elif key == ord('b'):
            current_color = 'blue'
            print("Changed to blue")
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("✅ Debug test completed")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc() 