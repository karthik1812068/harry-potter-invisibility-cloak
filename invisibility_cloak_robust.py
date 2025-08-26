#!/usr/bin/env python3
"""
Harry Potter Invisibility Cloak - ROBUST VERSION
This version fixes all frame reading errors and provides stable operation.
"""

import cv2
import numpy as np
import time
import threading

class InvisibilityCloakRobust:
    def __init__(self):
        """Initialize the invisibility cloak system"""
        self.cap = None
        self.background = None
        self.is_background_captured = False
        self.running = False
        self.frame_buffer = None
        self.frame_lock = threading.Lock()
        
        # More inclusive HSV ranges for better detection
        self.hsv_ranges = {
            'H_min': 0,
            'H_max': 20,
            'S_min': 30,
            'S_max': 255,
            'V_min': 30,
            'V_max': 255
        }
        
        # Color presets with better ranges
        self.color_presets = {
            'red': {'H_min': 0, 'H_max': 25, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255},
            'red2': {'H_min': 150, 'H_max': 180, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255},
            'green': {'H_min': 35, 'H_max': 85, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255},
            'blue': {'H_min': 100, 'H_max': 140, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255},
            'yellow': {'H_min': 15, 'H_max': 45, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255},
            'purple': {'H_min': 125, 'H_max': 165, 'S_min': 30, 'S_max': 255, 'V_min': 30, 'V_max': 255}
        }
        
        self.current_color = 'red'
        self.show_debug = True
        
    def initialize_camera(self):
        """Initialize the webcam capture with robust error handling"""
        print("🔧 Initializing camera...")
        
        # Try different camera indices and backends
        for camera_index in [0, 1]:
            for backend in [cv2.CAP_DSHOW, cv2.CAP_ANY]:
                try:
                    self.cap = cv2.VideoCapture(camera_index, backend)
                    if self.cap.isOpened():
                        # Set camera properties for stability
                        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
                        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
                        self.cap.set(cv2.CAP_PROP_FPS, 30)
                        self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 3)  # Increased buffer for stability
                        self.cap.set(cv2.CAP_PROP_AUTOFOCUS, 0)   # Disable autofocus
                        
                        print(f"✅ Camera initialized with index {camera_index}, backend {backend}")
                        return True
                except Exception as e:
                    print(f"Failed with index {camera_index}, backend {backend}: {e}")
                    if self.cap:
                        self.cap.release()
        
        print("❌ Failed to initialize camera")
        return False
    
    def camera_thread(self):
        """Separate thread for camera capture to prevent blocking"""
        print("📹 Starting camera capture thread...")
        
        while self.running:
            try:
                if self.cap and self.cap.isOpened():
                    ret, frame = self.cap.read()
                    if ret:
                        with self.frame_lock:
                            self.frame_buffer = frame.copy()
                    else:
                        # Brief pause if frame read fails
                        time.sleep(0.01)
                else:
                    time.sleep(0.01)
            except Exception as e:
                print(f"Camera thread error: {e}")
                time.sleep(0.01)
        
        print("📹 Camera thread stopped")
    
    def capture_background(self):
        """Capture the background frame"""
        print("📸 Capturing background... Stand out of frame and press 'b'")
        print("Press 'b' when ready to capture background")
        
        while True:
            if self.frame_buffer is None:
                time.sleep(0.1)
                continue
            
            with self.frame_lock:
                display_frame = self.frame_buffer.copy()
            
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
                with self.frame_lock:
                    self.background = self.frame_buffer.copy()
                self.is_background_captured = True
                print("✅ Background captured successfully!")
                print(f"Background shape: {self.background.shape}")
                cv2.destroyWindow('Background Capture')
                break
            elif key == ord('q'):
                return False
        
        return True
    
    def create_mask(self, frame):
        """Create a mask for the cloth color"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Create mask using current HSV ranges
        lower_hsv = np.array([self.hsv_ranges['H_min'], self.hsv_ranges['S_min'], self.hsv_ranges['V_min']])
        upper_hsv = np.array([self.hsv_ranges['H_max'], self.hsv_ranges['S_max'], self.hsv_ranges['V_max']])
        
        # Create mask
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
            return frame
        
        # Ensure dimensions match
        if mask.shape[:2] != frame.shape[:2]:
            mask = cv2.resize(mask, (frame.shape[1], frame.shape[0]))
        
        if self.background.shape[:2] != frame.shape[:2]:
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
        # Check if mask has detected pixels
        mask_pixels = np.sum(mask > 0)
        
        # If very few pixels detected, show original frame
        if mask_pixels < 500:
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
        
        # Start camera thread
        self.running = True
        camera_thread = threading.Thread(target=self.camera_thread)
        camera_thread.daemon = True
        camera_thread.start()
        
        # Wait for first frame
        print("⏳ Waiting for camera to start...")
        while self.frame_buffer is None:
            time.sleep(0.1)
        
        if not self.capture_background():
            self.running = False
            return
        
        print("🪄✨ Invisibility cloak activated! ✨🪄")
        print("Controls:")
        print("- Press 'r' for red cloth")
        print("- Press 'g' for green cloth") 
        print("- Press 'b' for blue cloth")
        print("- Press 'y' for yellow cloth")
        print("- Press 'p' for purple cloth")
        print("- Press 'd' to toggle debug mode")
        print("- Press 'q' to quit")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            # Get current frame from buffer
            if self.frame_buffer is None:
                time.sleep(0.01)
                continue
            
            with self.frame_lock:
                frame = self.frame_buffer.copy()
            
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
            
            # Display the result
            cv2.imshow('Harry Potter Invisibility Cloak - ROBUST', result)
            
            # Show debug windows if enabled
            if self.show_debug:
                cv2.imshow('Mask', mask)
                cv2.imshow('Original', frame)
                cv2.imshow('Background', self.background)
            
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
            elif key == ord('y'):
                self.change_color('yellow')
            elif key == ord('p'):
                self.change_color('purple')
            elif key == ord('d'):
                self.show_debug = not self.show_debug
                print(f"Debug mode: {'ON' if self.show_debug else 'OFF'}")
        
        self.cleanup()
    
    def cleanup(self):
        """Clean up resources"""
        print("🧹 Cleaning up...")
        self.running = False
        
        if self.cap:
            self.cap.release()
        
        cv2.destroyAllWindows()
        print("✅ Invisibility cloak deactivated! 👋")

def main():
    """Main function to run the invisibility cloak"""
    print("🪄✨ Welcome to Harry Potter Invisibility Cloak - ROBUST VERSION! ✨🪄")
    print("=" * 70)
    print("This version uses a separate camera thread for stable operation.")
    
    cloak = InvisibilityCloakRobust()
    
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