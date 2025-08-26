import cv2
import numpy as np
import time

class InvisibilityCloakGUI:
    def __init__(self):
        """Initialize the invisibility cloak system with GUI controls"""
        self.cap = None
        self.background = None
        self.is_background_captured = False
        
        # HSV color ranges with default values (more inclusive)
        self.hsv_ranges = {
            'H_min': 0,
            'H_max': 20,
            'S_min': 50,
            'S_max': 255,
            'V_min': 50,
            'V_max': 255
        }
        
        # Color presets (more inclusive)
        self.color_presets = {
            'red': {'H_min': 0, 'H_max': 20, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'red2': {'H_min': 160, 'H_max': 180, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'green': {'H_min': 35, 'H_max': 85, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'blue': {'H_min': 100, 'H_max': 140, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'yellow': {'H_min': 15, 'H_max': 45, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255},
            'purple': {'H_min': 125, 'H_max': 165, 'S_min': 50, 'S_max': 255, 'V_min': 50, 'V_max': 255}
        }
        
        self.current_preset = 'red'
        
        # Create trackbar window
        self.create_trackbars()
        
    def create_trackbars(self):
        """Create trackbar window for HSV adjustment"""
        cv2.namedWindow('HSV Controls', cv2.WINDOW_AUTOSIZE)
        
        # Create trackbars
        cv2.createTrackbar('H_min', 'HSV Controls', self.hsv_ranges['H_min'], 179, self.on_h_min_change)
        cv2.createTrackbar('H_max', 'HSV Controls', self.hsv_ranges['H_max'], 179, self.on_h_max_change)
        cv2.createTrackbar('S_min', 'HSV Controls', self.hsv_ranges['S_min'], 255, self.on_s_min_change)
        cv2.createTrackbar('S_max', 'HSV Controls', self.hsv_ranges['S_max'], 255, self.on_s_max_change)
        cv2.createTrackbar('V_min', 'HSV Controls', self.hsv_ranges['V_min'], 255, self.on_v_min_change)
        cv2.createTrackbar('V_max', 'HSV Controls', self.hsv_ranges['V_max'], 255, self.on_v_max_change)
        
        # Create preset buttons
        cv2.createTrackbar('Preset', 'HSV Controls', 0, len(self.color_presets) - 1, self.on_preset_change)
        
    def on_h_min_change(self, value):
        """Callback for H_min trackbar"""
        self.hsv_ranges['H_min'] = value
        
    def on_h_max_change(self, value):
        """Callback for H_max trackbar"""
        self.hsv_ranges['H_max'] = value
        
    def on_s_min_change(self, value):
        """Callback for S_min trackbar"""
        self.hsv_ranges['S_min'] = value
        
    def on_s_max_change(self, value):
        """Callback for S_max trackbar"""
        self.hsv_ranges['S_max'] = value
        
    def on_v_min_change(self, value):
        """Callback for V_min trackbar"""
        self.hsv_ranges['V_min'] = value
        
    def on_v_max_change(self, value):
        """Callback for V_max trackbar"""
        self.hsv_ranges['V_max'] = value
        
    def on_preset_change(self, value):
        """Callback for preset trackbar"""
        preset_names = list(self.color_presets.keys())
        preset_name = preset_names[value]
        self.load_preset(preset_name)
        
    def load_preset(self, preset_name):
        """Load a color preset"""
        if preset_name in self.color_presets:
            preset = self.color_presets[preset_name]
            self.hsv_ranges.update(preset)
            self.current_preset = preset_name
            
            # Update trackbars
            cv2.setTrackbarPos('H_min', 'HSV Controls', self.hsv_ranges['H_min'])
            cv2.setTrackbarPos('H_max', 'HSV Controls', self.hsv_ranges['H_max'])
            cv2.setTrackbarPos('S_min', 'HSV Controls', self.hsv_ranges['S_min'])
            cv2.setTrackbarPos('S_max', 'HSV Controls', self.hsv_ranges['S_max'])
            cv2.setTrackbarPos('V_min', 'HSV Controls', self.hsv_ranges['V_min'])
            cv2.setTrackbarPos('V_max', 'HSV Controls', self.hsv_ranges['V_max'])
            
            print(f"Loaded {preset_name} preset")
    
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
        """Create a mask for the cloth color using current HSV values"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask using current HSV ranges
        lower_hsv = np.array([self.hsv_ranges['H_min'], self.hsv_ranges['S_min'], self.hsv_ranges['V_min']])
        upper_hsv = np.array([self.hsv_ranges['H_max'], self.hsv_ranges['S_max'], self.hsv_ranges['V_max']])
        
        mask = cv2.inRange(hsv, lower_hsv, upper_hsv)
        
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
            print("Warning: No background captured, returning original frame")
            return frame
        
        # Ensure mask and frame have same dimensions
        if mask.shape[:2] != frame.shape[:2]:
            print(f"Warning: Mask shape {mask.shape} != frame shape {frame.shape}")
            mask = cv2.resize(mask, (frame.shape[1], frame.shape[0]))
        
        if self.background.shape[:2] != frame.shape[:2]:
            print(f"Warning: Background shape {self.background.shape} != frame shape {frame.shape}")
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
        # Check if mask has any detected pixels
        mask_pixels = np.sum(mask > 0)
        if mask_pixels < 100:  # If very few pixels detected, show original frame
            print(f"Warning: Very few mask pixels detected ({mask_pixels}), showing original frame")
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
    
    def show_debug_info(self, frame, mask):
        """Show debug information including mask and HSV values"""
        # Create debug window
        debug_frame = np.zeros((200, 300, 3), dtype=np.uint8)
        
        # Display current HSV values
        cv2.putText(debug_frame, f"H: {self.hsv_ranges['H_min']}-{self.hsv_ranges['H_max']}", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(debug_frame, f"S: {self.hsv_ranges['S_min']}-{self.hsv_ranges['S_max']}", 
                   (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(debug_frame, f"V: {self.hsv_ranges['V_min']}-{self.hsv_ranges['V_max']}", 
                   (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(debug_frame, f"Preset: {self.current_preset}", 
                   (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(debug_frame, "Controls:", (10, 150), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(debug_frame, "Adjust HSV sliders", (10, 170), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        cv2.putText(debug_frame, "Use preset trackbar", (10, 185), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        cv2.imshow('Debug Info', debug_frame)
        
        # Show mask
        cv2.imshow('Mask', mask)
    
    def run(self):
        """Main loop for the invisibility cloak with GUI"""
        if not self.initialize_camera():
            return
        
        if not self.capture_background():
            return
        
        print("Invisibility cloak activated! 🪄✨")
        print("Use the HSV Controls window to adjust color detection in real-time!")
        print("Press 'q' to quit")
        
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
            
            # Debug info
            if frame_count % 30 == 0:
                print(f"Frame shape: {frame.shape}, Background: {self.background.shape if self.background is not None else 'None'}")
            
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
            cv2.putText(result, f"Preset: {self.current_preset.upper()}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(result, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(result, f"Frame: {frame.shape}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            cv2.putText(result, f"Background: {self.background.shape if self.background is not None else 'None'}", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            
            # Display the result
            cv2.imshow('Harry Potter Invisibility Cloak', result)
            
            # Show debug information
            self.show_debug_info(frame, mask)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Invisibility cloak deactivated! 👋")

def main():
    """Main function to run the invisibility cloak with GUI"""
    print("🪄✨ Welcome to Harry Potter Invisibility Cloak with GUI! ✨🪄")
    print("=" * 60)
    print("This version includes real-time HSV adjustment controls!")
    
    cloak = InvisibilityCloakGUI()
    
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
