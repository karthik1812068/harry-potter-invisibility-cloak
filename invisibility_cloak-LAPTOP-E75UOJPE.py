import cv2
import numpy as np
import time

class InvisibilityCloak:
    def __init__(self):
        self.cap = None
        self.background = None
        self.is_capturing = False
        self.is_running = False
        
        # HSV color range for red cloak detection
        # Red wraps around in HSV, so we need two ranges
        self.lower_red1 = np.array([0, 100, 100])
        self.upper_red1 = np.array([10, 255, 255])
        self.lower_red2 = np.array([160, 100, 100])
        self.upper_red2 = np.array([180, 255, 255])
        
        # Kernel for morphological operations
        self.kernel = np.ones((5, 5), np.uint8)
        
    def start_camera(self):
        """Initialize the webcam"""
        self.cap = cv2.VideoCapture(0)
        if not self.cap.isOpened():
            print("Error: Could not open webcam")
            return False
        return True
    
    def capture_background(self):
        """Capture the static background without the cloak"""
        print("Capturing background... Please move the red cloak out of view.")
        print("Press 'b' to capture background or 'q' to quit")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                continue
                
            # Display instructions
            cv2.putText(frame, "Press 'b' to capture background", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(frame, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            cv2.imshow('Capture Background', frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('b'):
                self.background = frame.copy()
                print("Background captured successfully!")
                break
            elif key == ord('q'):
                return False
                
        cv2.destroyAllWindows()
        return True
    
    def create_mask(self, frame):
        """Create a mask for the red cloak"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create masks for both red ranges
        mask1 = cv2.inRange(hsv, self.lower_red1, self.upper_red1)
        mask2 = cv2.inRange(hsv, self.lower_red2, self.upper_red2)
        
        # Combine masks
        mask = mask1 + mask2
        
        # Morphological operations to clean up the mask
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, self.kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, self.kernel)
        
        # Remove noise
        mask = cv2.medianBlur(mask, 5)
        
        return mask
    
    def apply_invisibility_effect(self, frame, mask):
        """Apply the invisibility effect by replacing cloak with background"""
        # Create inverse mask
        mask_inv = cv2.bitwise_not(mask)
        
        # Extract background and foreground
        background = cv2.bitwise_and(self.background, self.background, mask=mask)
        foreground = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Combine background and foreground
        result = cv2.add(background, foreground)
        
        return result
    
    def run(self):
        """Main application loop"""
        if not self.start_camera():
            return
            
        if not self.capture_background():
            return
            
        print("Invisibility cloak active! Press 'q' to quit, 'r' to recapture background")
        print("Wave your red cloak in front of the camera to see the magic!")
        
        self.is_running = True
        
        while self.is_running:
            ret, frame = self.cap.read()
            if not ret:
                continue
            
            # Create mask for red cloak
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Display the result
            cv2.imshow('Invisibility Cloak', result)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('r'):
                if self.capture_background():
                    print("Background recaptured! Continue with the magic...")
                else:
                    break
            
            # Add a small delay for smooth performance
            time.sleep(0.01)
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Invisibility cloak deactivated!")

def main():
    """Main function to run the application"""
    print("=" * 60)
    print("🌟 HARRY POTTER INVISIBILITY CLOAK 🌟")
    print("=" * 60)
    print("This application will make your red cloak invisible!")
    print("Requirements:")
    print("- A red cloth/cloak")
    print("- Good lighting")
    print("- Webcam access")
    print("=" * 60)
    
    # Create and run the invisibility cloak
    cloak = InvisibilityCloak()
    
    try:
        cloak.run()
    except KeyboardInterrupt:
        print("\nApplication interrupted by user")
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        cloak.cleanup()

if __name__ == "__main__":
    main()


