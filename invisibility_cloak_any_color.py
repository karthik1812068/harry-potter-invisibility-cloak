#!/usr/bin/env python3
"""
Harry Potter Invisibility Cloak - ANY COLOR VERSION
This version can detect and make ANY color blanket/towel invisible!
"""

import cv2
import numpy as np
import time

class InvisibilityCloakAnyColor:
    def __init__(self):
        """Initialize the invisibility cloak system"""
        self.cap = None
        self.background = None
        
        # Default HSV ranges for grey/neutral colors (common in blankets/towels)
        self.hsv_ranges = {
            'H_min': 0,
            'H_max': 180,     # Full hue range
            'S_min': 0,       # Low saturation (grey/neutral)
            'S_max': 100,     # Not too saturated
            'V_min': 50,      # Medium brightness
            'V_max': 200      # Not too bright
        }
        
        # Color presets for common blanket/towel colors
        self.color_presets = {
            'grey': {'H_min': 0, 'H_max': 180, 'S_min': 0, 'S_max': 100, 'V_min': 50, 'V_max': 200},
            'blue': {'H_min': 100, 'H_max': 130, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'green': {'H_min': 40, 'H_max': 80, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'red': {'H_min': 0, 'H_max': 20, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'yellow': {'H_min': 20, 'H_max': 40, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'purple': {'H_min': 130, 'H_max': 160, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'orange': {'H_min': 10, 'H_max': 25, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'pink': {'H_min': 140, 'H_max': 170, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255}
        }
        
        self.current_color = 'grey'  # Start with grey (common blanket color)
        
    def initialize_camera(self):
        """Initialize the webcam capture"""
        print("🔧 Initializing camera...")
        
        # Try to open camera with index 0
        self.cap = cv2.VideoCapture(0)
        
        if not self.cap.isOpened():
            print("❌ Failed to open camera with index 0, trying index 1...")
            self.cap = cv2.VideoCapture(1)
            
        if not self.cap.isOpened():
            print("❌ Failed to open camera")
            return False
        
        # Set camera properties
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.cap.set(cv2.CAP_PROP_FPS, 30)
        
        print("✅ Camera initialized successfully!")
        return True
    
    def capture_background(self):
        """Capture the background frame"""
        print("📸 Capturing background... Stand out of frame and press 'b'")
        print("Press 'b' when ready to capture background")
        
        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Could not read frame")
                continue
            
            # Display instructions on frame
            display_frame = frame.copy()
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
                print("✅ Background captured successfully!")
                print(f"Background shape: {self.background.shape}")
                cv2.destroyWindow('Background Capture')
                break
            elif key == ord('q'):
                return False
        
        return True
    
    def create_mask(self, frame):
        """Create a mask for the cloth color with flexible detection"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask using current HSV ranges
        lower_hsv = np.array([self.hsv_ranges['H_min'], self.hsv_ranges['S_min'], self.hsv_ranges['V_min']])
        upper_hsv = np.array([self.hsv_ranges['H_max'], self.hsv_ranges['S_max'], self.hsv_ranges['V_max']])
        
        # Create primary mask
        mask = cv2.inRange(hsv, lower_hsv, upper_hsv)
        
        # For red, also check the upper range (red wraps around in HSV)
        if self.current_color == 'red':
            lower_hsv2 = np.array([160, self.hsv_ranges['S_min'], self.hsv_ranges['V_min']])
            upper_hsv2 = np.array([180, self.hsv_ranges['S_max'], self.hsv_ranges['V_max']])
            mask2 = cv2.inRange(hsv, lower_hsv2, upper_hsv2)
            mask = cv2.bitwise_or(mask, mask2)
        
        # Apply morphological operations to clean up the mask
        kernel = np.ones((5, 5), np.uint8)  # Larger kernel for blankets
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Apply Gaussian blur for smoother edges
        mask = cv2.GaussianBlur(mask, (5, 5), 0)
        
        return mask
    
    def apply_invisibility_effect(self, frame, mask):
        """Apply the invisibility effect by replacing cloth with background"""
        if self.background is None:
            return frame
        
        # Ensure dimensions match
        if mask.shape[:2] != frame.shape[:2]:
            mask = cv2.resize(mask, (frame.shape[1], frame.shape[0]))
        
        if self.background.shape[:2] != frame.shape[:2]:
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
        # Check if mask has detected pixels
        mask_pixels = np.sum(mask > 0)
        
        # If very few pixels detected, show original frame
        if mask_pixels < 200:  # Lower threshold for blankets
            return frame
        
        # If too many pixels detected (over-detection), show original frame
        if mask_pixels > 50000:  # Higher threshold for blankets
            print(f"⚠️ Too many pixels detected ({mask_pixels}), showing original frame")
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
        if color in self.color_presets:
            self.current_color = color
            preset = self.color_presets[color]
            self.hsv_ranges.update(preset)
            print(f"Changed detection color to: {color}")
            print(f"HSV ranges: H({preset['H_min']}-{preset['H_max']}), S({preset['S_min']}-{preset['S_max']}), V({preset['V_min']}-{preset['V_max']})")
        else:
            print(f"Color {color} not supported. Available colors: {list(self.color_presets.keys())}")
    
    def run(self):
        """Main loop for the invisibility cloak"""
        if not self.initialize_camera():
            return
        
        if not self.capture_background():
            return
        
        print("🪄✨ Invisibility cloak activated! ✨🪄")
        print("Controls:")
        print("- Press '1' for grey blanket (default)")
        print("- Press '2' for blue blanket")
        print("- Press '3' for green blanket")
        print("- Press '4' for red cloth")
        print("- Press '5' for yellow blanket")
        print("- Press '6' for purple blanket")
        print("- Press '7' for orange blanket")
        print("- Press '8' for pink blanket")
        print("- Press 'q' to quit")
        print("\n💡 TIP: Use any blanket, towel, or cloth!")
        print("💡 TIP: Start with grey if using a grey blanket!")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            # Read frame from camera
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Could not read frame")
                continue
            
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
            cv2.putText(result, f"Mask pixels: {np.sum(mask > 0)}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            
            # Add instructions
            cv2.putText(result, "Hold blanket close to camera", (10, 120), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 0), 1)
            
            # Display the result
            cv2.imshow('Harry Potter Invisibility Cloak - ANY COLOR', result)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('1'):
                self.change_color('grey')
            elif key == ord('2'):
                self.change_color('blue')
            elif key == ord('3'):
                self.change_color('green')
            elif key == ord('4'):
                self.change_color('red')
            elif key == ord('5'):
                self.change_color('yellow')
            elif key == ord('6'):
                self.change_color('purple')
            elif key == ord('7'):
                self.change_color('orange')
            elif key == ord('8'):
                self.change_color('pink')
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("🧹 Cleaning up...")
        
        if self.cap:
            self.cap.release()
        
        cv2.destroyAllWindows()
        print("✅ Invisibility cloak deactivated! 👋")

def main():
    """Main function to run the invisibility cloak"""
    print("🪄✨ Welcome to Harry Potter Invisibility Cloak - ANY COLOR VERSION! ✨🪄")
    print("=" * 70)
    print("This version can detect and make ANY color blanket/towel invisible!")
    print("💡 Use any blanket, towel, or cloth you have!")
    
    cloak = InvisibilityCloakAnyColor()
    
    try:
        cloak.run()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user")
        cloak.cleanup()
    except Exception as e:
        print(f"An error occurred: {e}")
        import traceback
        traceback.print_exc()
        cloak.cleanup()

if __name__ == "__main__":
    main() 