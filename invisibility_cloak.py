import cv2
import numpy as np
import time

class InvisibilityCloak:
    def __init__(self):
        """Initialize the invisibility cloak system"""
        self.cap = None
        self.background = None
        self.is_background_captured = False
        
        # HSV color range for red cloth (adjust these values for different colors)
        # Red wraps around in HSV, so we need two ranges
        self.lower_red1 = np.array([0, 100, 100])
        self.upper_red1 = np.array([10, 255, 255])
        self.lower_red2 = np.array([160, 100, 100])
        self.upper_red2 = np.array([180, 255, 255])
        
        # Alternative color ranges for different cloth colors
        self.color_ranges = {
            'red': {
                'lower1': np.array([0, 100, 100]),
                'upper1': np.array([10, 255, 255]),
                'lower2': np.array([160, 100, 100]),
                'upper2': np.array([180, 255, 255])
            },
            'blue': {
                'lower1': np.array([100, 100, 100]),
                'upper1': np.array([130, 255, 255]),
                'lower2': None,
                'upper2': None
            },
            'green': {
                'lower1': np.array([40, 100, 100]),
                'upper1': np.array([80, 255, 255]),
                'lower2': None,
                'upper2': None
            }
        }
        
        self.current_color = 'red'
        
    def initialize_camera(self):
        """Initialize the webcam capture"""
        # Try different camera indices
        for camera_index in [0, 1, -1]:
            self.cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
            if self.cap.isOpened():
                break
        
        if not self.cap.isOpened():
            print("Error: Could not open webcam")
            return False
        
        # Set camera properties for better performance
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        # Additional Windows-specific settings
        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)
        
        print("Camera initialized successfully!")
        return True
    
    def capture_background(self):
        """Capture the background frame"""
        print("Capturing background... Stand out of frame and press 'b'")
        print("Press 'b' when ready to capture background")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("Error: Could not read frame")
                continue
            
            # Create a copy for display
            display_frame = frame.copy()
            
            # Display instructions
            cv2.putText(display_frame, "Press 'b' to capture background", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(display_frame, "Make sure you are OUT of frame!", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            
            # Show the frame
            cv2.imshow('Background Capture', display_frame)
            
            key = cv2.waitKey(1) & 0xFF
            if key == ord('b'):
                self.background = frame.copy()
                self.is_background_captured = True
                print("Background captured successfully!")
                print("Background shape:", self.background.shape)
                cv2.destroyWindow('Background Capture')
                break
            elif key == ord('q'):
                return False
        
        return True
    
    def create_mask(self, frame):
        """Create a mask for the cloth color"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Get current color range
        color_range = self.color_ranges[self.current_color]
        
        # Create mask for the first range
        mask1 = cv2.inRange(hsv, color_range['lower1'], color_range['upper1'])
        
        # Create mask for the second range (if it exists)
        if color_range['lower2'] is not None and color_range['upper2'] is not None:
            mask2 = cv2.inRange(hsv, color_range['lower2'], color_range['upper2'])
            mask = mask1 + mask2
        else:
            mask = mask1
        
        # Apply morphological operations to clean up the mask
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Apply Gaussian blur for smoother edges
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        
        return mask
    
    def apply_invisibility_effect(self, frame, mask):
        """Apply the invisibility effect by replacing cloth with background"""
        if self.background is None:
            return frame
        
        # Create the final mask (cloth area = 1, background = 0)
        mask_3d = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR) / 255.0
        
        # Extract cloth region from current frame
        cloth_region = frame * mask_3d
        
        # Extract background region
        background_region = self.background * (1 - mask_3d)
        
        # Combine to create invisibility effect
        result = cloth_region + background_region
        
        return result.astype(np.uint8)
    
    def change_color(self, color):
        """Change the cloth color to detect"""
        if color in self.color_ranges:
            self.current_color = color
            print(f"Changed detection color to: {color}")
        else:
            print(f"Color {color} not supported. Available colors: {list(self.color_ranges.keys())}")
    
    def run(self):
        """Main loop for the invisibility cloak"""
        if not self.initialize_camera():
            return
        
        if not self.capture_background():
            return
        
        print("Invisibility cloak activated! 🪄✨")
        print("Controls:")
        print("- Press 'r' for red cloth")
        print("- Press 'g' for green cloth") 
        print("- Press 'b' for blue cloth")
        print("- Press 'q' to quit")
        
        frame_count = 0
        start_time = time.time()
        
        consecutive_errors = 0
        max_consecutive_errors = 10
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                consecutive_errors += 1
                print(f"Error: Could not read frame (attempt {consecutive_errors}/{max_consecutive_errors})")
                
                # Try to recover camera if too many consecutive errors
                if consecutive_errors >= max_consecutive_errors:
                    print("Too many consecutive errors. Attempting to recover camera...")
                    self.cap.release()
                    time.sleep(1)
                    if not self.initialize_camera():
                        print("Failed to recover camera. Exiting...")
                        break
                    consecutive_errors = 0
                    continue
                
                # Wait a bit before trying again
                time.sleep(0.1)
                continue
            
            # Reset error counter on successful frame
            consecutive_errors = 0
            
            # Create mask for cloth detection
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Calculate and display FPS
            frame_count += 1
            if frame_count % 30 == 0:
                elapsed_time = time.time() - start_time
                fps = 30 / elapsed_time
                start_time = time.time()
                frame_count = 0
            
            # Add information overlay
            cv2.putText(result, f"Color: {self.current_color.upper()}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(result, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            
            # Display the result
            cv2.imshow('Harry Potter Invisibility Cloak', result)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('r'):
                self.change_color('red')
            elif key == ord('g'):
                self.change_color('green')
            elif key == ord('b'):
                self.change_color('blue')
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Invisibility cloak deactivated! 👋")

def main():
    """Main function to run the invisibility cloak"""
    print("🪄✨ Welcome to Harry Potter Invisibility Cloak! ✨🪄")
    print("=" * 50)
    
    cloak = InvisibilityCloak()
    
    try:
        cloak.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
        cloak.cleanup()
    except Exception as e:
        print(f"An error occurred: {e}")
        cloak.cleanup()

if __name__ == "__main__":
    main() 
