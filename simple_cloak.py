import cv2
import numpy as np
import time

def main():
    """Simple invisibility cloak application"""
    print("🌟 HARRY POTTER INVISIBILITY CLOAK 🌟")
    print("=" * 50)
    print("This will make your red cloak invisible!")
    print("Requirements: Red cloth/cloak, good lighting, webcam")
    print("=" * 50)
    
    # Initialize camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam!")
        return
    
    # HSV color ranges for red detection
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])
    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([180, 255, 255])
    
    # Kernel for morphological operations
    kernel = np.ones((5, 5), np.uint8)
    
    print("\nStep 1: Capturing background...")
    print("Move the red cloak out of view, then press 'b' to capture")
    print("Press 'q' to quit")
    
    background = None
    while background is None:
        ret, frame = cap.read()
        if not ret:
            continue
            
        # Show instructions on frame
        cv2.putText(frame, "Press 'b' to capture background", (10, 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.putText(frame, "Press 'q' to quit", (10, 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        cv2.imshow('Capture Background', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('b'):
            background = frame.copy()
            print("Background captured! Starting invisibility effect...")
        elif key == ord('q'):
            break
    
    cv2.destroyAllWindows()
    
    if background is None:
        print("No background captured. Exiting...")
        cap.release()
        return
    
    print("\nStep 2: Invisibility effect active!")
    print("Wave your red cloak in front of the camera!")
    print("Press 'q' to quit, 'r' to recapture background")
    
    while True:
        ret, frame = cap.read()
        if not ret:
            continue
        
        # Convert to HSV and create mask
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
        mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
        mask = mask1 + mask2
        
        # Clean up mask
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        mask = cv2.medianBlur(mask, 5)
        
        # Apply invisibility effect
        mask_inv = cv2.bitwise_not(mask)
        background_part = cv2.bitwise_and(background, background, mask=mask)
        foreground_part = cv2.bitwise_and(frame, frame, mask=mask_inv)
        result = cv2.add(background_part, foreground_part)
        
        # Display result
        cv2.imshow('Invisibility Cloak', result)
        
        # Handle key presses
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('r'):
            print("Recapturing background... Move cloak out of view and press 'b'")
            while True:
                ret, frame = cap.read()
                if not ret:
                    continue
                    
                cv2.putText(frame, "Press 'b' to capture new background", (10, 30), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
                cv2.imshow('Recapture Background', frame)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('b'):
                    background = frame.copy()
                    print("New background captured!")
                    break
                elif key == ord('q'):
                    break
            cv2.destroyAllWindows()
    
    # Cleanup
    cap.release()
    cv2.destroyAllWindows()
    print("\nInvisibility cloak deactivated! Thanks for the magic!")

if __name__ == "__main__":
    main()



