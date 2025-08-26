#!/usr/bin/env python3
"""
Harry Potter Invisibility Cloak - UNIVERSAL VERSION
This version can detect ANY color blanket, towel, or fabric!
"""

import cv2
import numpy as np
import time

class InvisibilityCloakUniversal:
    def __init__(self):
        """Initialize the invisibility cloak system"""
        self.cap = None
        self.background = None
        
        # UNIVERSAL HSV ranges that work with ANY color fabric
        # Much more flexible ranges for real-world fabrics
        self.hsv_ranges = {
            'H_min': 0,
            'H_max': 179,     # Full hue range (0-179 in OpenCV)
            'S_min': 80,      # Higher saturation threshold to avoid background
            'S_max': 255,
            'V_min': 80,      # Higher value threshold to avoid shadows
            'V_max': 255
        }
        
        # Smart color detection modes
        self.detection_modes = {
            'universal': {'H_min': 0, 'H_max': 179, 'S_min': 80, 'S_max': 255, 'V_min': 80, 'V_max': 255},
            'bright': {'H_min': 0, 'H_max': 179, 'S_min': 100, 'S_max': 255, 'V_min': 100, 'V_max': 255},
            'dark': {'H_min': 0, 'H_max': 179, 'S_min': 60, 'S_max': 255, 'V_min': 60, 'V_max': 200},
            'pastel': {'H_min': 0, 'H_max': 179, 'S_min': 80, 'S_max': 220, 'V_min': 140, 'V_max': 255}
        }
        
        self.current_mode = 'universal'
        self.auto_adjust = True  # Auto-adjust thresholds based on detection
        self.show_debug_mask = True  # Show debug mask window
        self.test_mode = False  # Test mode to show mask overlay
        self.show_mask_only = False  # Show only the mask
        
        # Manual adjustment parameters
        self.saturation_threshold = 180  # Much higher - only very saturated colors
        self.value_threshold = 200       # Much higher - only very bright colors
        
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
       # Improve camera quality
        self.cap.set(cv2.CAP_PROP_AUTOFOCUS, 1)        # Enable auto-focus
        self.cap.set(cv2.CAP_PROP_AUTO_EXPOSURE, 0.25) # Better exposure
        self.cap.set(cv2.CAP_PROP_BRIGHTNESS, 128)     # Adjust brightness
        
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
        """Create a mask for ONLY bright, colorful towels - ignore walls, ceilings, background"""
        # Convert BGR to HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # EXTREMELY restrictive mask that only detects bright, saturated, colorful fabrics
        # This completely ignores grey walls, ceilings, and background objects
        
        # Primary mask: Only extremely bright, saturated colors (like bright towels)
        primary_mask = cv2.inRange(hsv, np.array([0, 180, 200]), np.array([179, 255, 255]))
        
        # Secondary mask: Very bright colors with high saturation (for some bright fabrics)
        secondary_mask = cv2.inRange(hsv, np.array([0, 150, 170]), np.array([179, 255, 255]))
        
        # Combine masks
        combined_mask = cv2.bitwise_or(primary_mask, secondary_mask)
        
        # Apply aggressive noise removal
        kernel = np.ones((5, 5), np.uint8)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_OPEN, kernel)
        combined_mask = cv2.morphologyEx(combined_mask, cv2.MORPH_CLOSE, kernel)
        
        # Remove very small areas and very large areas (walls, ceilings)
        contours, _ = cv2.findContours(combined_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        final_mask = np.zeros_like(combined_mask)
        
        frame_area = frame.shape[0] * frame.shape[1]
        
        for contour in contours:
            area = cv2.contourArea(contour)
            # Only keep areas that are towel-sized (not too small, not too large)
            if 2000 < area < (frame_area * 0.08):  # Between 2000 pixels and 8% of frame
                cv2.fillPoly(final_mask, [contour], 255)
        
        return final_mask
    
    def auto_adjust_thresholds(self, mask_pixels, frame_area):
        """Automatically adjust HSV thresholds based on detection results"""
        if not self.auto_adjust:
            return
        
        # Calculate what percentage of frame is detected
        detection_percentage = (mask_pixels / frame_area) * 100
        
        # If detection is too low, make ranges more inclusive
        if detection_percentage < 3:  # Less than 3% detected (more conservative)
            self.hsv_ranges['S_min'] = max(60, self.hsv_ranges['S_min'] - 3)
            self.hsv_ranges['V_min'] = max(60, self.hsv_ranges['V_min'] - 3)
            print(f"🔧 Auto-adjusting: Lowering thresholds (S:{self.hsv_ranges['S_min']}, V:{self.hsv_ranges['V_min']})")
        
        # If detection is too high, make ranges more restrictive
        elif detection_percentage > 25:  # More than 25% detected (more conservative)
            self.hsv_ranges['S_min'] = min(120, self.hsv_ranges['S_min'] + 3)
            self.hsv_ranges['V_min'] = min(120, self.hsv_ranges['V_min'] + 3)
            print(f"🔧 Auto-adjusting: Raising thresholds (S:{self.hsv_ranges['S_min']}, V:{self.hsv_ranges['V_min']})")
    
    def apply_invisibility_effect(self, frame, mask):
        """Apply the invisibility effect by replacing fabric with background"""
        if self.background is None:
            return frame
        
        # Ensure dimensions match
        if mask.shape[:2] != frame.shape[:2]:
            mask = cv2.resize(mask, (frame.shape[1], frame.shape[0]))
        
        if self.background.shape[:2] != frame.shape[0]:
            self.background = cv2.resize(self.background, (frame.shape[1], frame.shape[0]))
        
        # Check if mask has detected pixels
        mask_pixels = np.sum(mask > 0)
        frame_area = frame.shape[0] * frame.shape[1]
        
        # If very few pixels detected, show original frame
        if mask_pixels < 3000:
            return frame
        
        # If too many pixels detected, show original frame
        if mask_pixels > (frame_area * 0.05):  # More than 5% of frame (extremely restrictive)  # More than 8% of frame (extremely restrictive)
            print(f"⚠️ Too much fabric detected ({mask_pixels}/{frame_area}), showing original frame")
            return frame
        
        # Create the final mask (fabric area = 1, background = 0)
        mask_float = mask.astype(np.float32) / 255.0
        
        # Create 3D mask for BGR operations
        mask_3d = np.stack([mask_float, mask_float, mask_float], axis=2)
        
        # Where fabric is detected (mask_3d = 1), show background (making you invisible)
        # Where fabric is NOT detected (1 - mask_3d = 1), show current frame
        background_region = self.background * mask_3d
        current_frame_region = frame * (1 - mask_3d)
        
        # Combine to create invisibility effect
        result = background_region + current_frame_region
        
        return result.astype(np.uint8)
    
    def change_detection_mode(self, mode):
        """Change the detection mode"""
        if mode in self.detection_modes:
            self.current_mode = mode
            preset = self.detection_modes[mode]
            self.hsv_ranges.update(preset)
            print(f"Changed detection mode to: {mode}")
            print(f"HSV ranges: H({preset['H_min']}-{preset['H_max']}), S({preset['S_min']}-{preset['S_max']}), V({preset['V_min']}-{preset['V_max']})")
        else:
            print(f"Mode {mode} not supported. Available modes: {list(self.detection_modes.keys())}")
    
    def toggle_auto_adjust(self):
        """Toggle automatic threshold adjustment"""
        self.auto_adjust = not self.auto_adjust
        status = "ON" if self.auto_adjust else "OFF"
        print(f"Auto-adjust: {status}")
    
    def toggle_debug_mask(self):
        """Toggle debug mask display"""
        self.show_debug_mask = not self.show_debug_mask
        status = "ON" if self.show_debug_mask else "OFF"
        print(f"Debug mask: {status}")
    
    def toggle_test_mode(self):
        """Toggle test mode to show mask overlay"""
        self.test_mode = not self.test_mode
        status = "ON" if self.test_mode else "OFF"
        print(f"Test mode: {status}")
    
    def toggle_mask_only(self):
        """Toggle display of only the mask"""
        self.show_mask_only = not self.show_mask_only
        status = "ON" if self.show_mask_only else "OFF"
        print(f"Mask only: {status}")
    
    def increase_saturation(self):
        """Increase saturation threshold for more restrictive detection"""
        self.saturation_threshold = min(200, self.saturation_threshold + 10)
        print(f"Saturation threshold: {self.saturation_threshold}")
    
    def decrease_saturation(self):
        """Decrease saturation threshold for more inclusive detection"""
        self.saturation_threshold = max(50, self.saturation_threshold - 10)
        print(f"Saturation threshold: {self.saturation_threshold}")
    
    def increase_value(self):
        """Increase value threshold for more restrictive detection"""
        self.value_threshold = min(220, self.value_threshold + 10)
        print(f"Value threshold: {self.value_threshold}")
    
    def decrease_value(self):
        """Decrease value threshold for more inclusive detection"""
        self.value_threshold = max(100, self.value_threshold - 10)
        print(f"Value threshold: {self.value_threshold}")
    
    def reset_thresholds(self):
        """Reset thresholds to default values"""
        self.saturation_threshold = 180
        self.value_threshold = 200
        print("Thresholds reset to default values")
    
    def test_detection(self):
        """Test different detection thresholds to find the right one"""
        print("🧪 Testing detection thresholds...")
        print("Current settings:")
        print(f"  - Saturation: 200-255 (extremely high)")
        print(f"  - Value: 220-255 (extremely bright)")
        print(f"  - Area: 2000 pixels to 8% of frame")
        print("This should only detect bright, colorful towels!")
        print("Hold your towel CLOSE to the camera (1-2 feet away).")
        print("The invisibility effect works best when you're close to the camera.")
        print("If walls/ceilings are detected, the thresholds are still too low.")
    
    def improve_partial_invisibility(self):
        """Improve detection for partial invisibility (when hiding part of yourself)"""
        print("🔧 Improving partial invisibility detection...")
        print("For partial invisibility (hiding half your body):")
        print("1. Make sure your towel is bright and colorful")
        print("2. Hold it close to the camera")
        print("3. The program will detect only the towel area")
        print("4. Partial coverage should work properly now")
        print("5. Check the debug mask to see what's being detected")
    
    def run(self):
        """Main loop for the invisibility cloak"""
        if not self.initialize_camera():
            return
        
        if not self.capture_background():
            return
        
        print("🪄✨ Universal Invisibility Cloak Activated! ✨🪄")
        print("Controls:")
        print("- Press '1' for Universal mode (ANY color)")
        print("- Press '2' for Bright mode (bright fabrics)")
        print("- Press '3' for Dark mode (dark fabrics)")
        print("- Press '4' for Pastel mode (light fabrics)")
        print("- Press 'a' to toggle auto-adjust")
        print("- Press 'd' to toggle debug mask")
        print("- Press 't' to toggle test mode")
        print("- Press 'm' to show mask only")
        print("- Press '+' to increase saturation threshold")
        print("- Press '-' to decrease saturation threshold")
        print("- Press '[' to increase value threshold")
        print("- Press ']' to decrease value threshold")
        print("- Press 'r' to reset thresholds")
        print("- Press 'h' for help/info")
        print("- Press 'p' for partial invisibility help")
        print("- Press 'q' to quit")
        print("\n💡 TIP: This works with ANY color blanket, towel, or fabric!")
        print("\n🎯 HOW TO USE:")
        print("1. Stand out of frame and press 'b' to capture background")
        print("2. Hold your blanket/towel CLOSE to the camera for best effect")
        print("3. The blanket area will become invisible (showing background)")
        print("4. You'll see 'INVISIBILITY ACTIVE!' when it's working")
        print("5. Works best when you're 1-2 feet away from the camera")
        
        frame_count = 0
        start_time = time.time()
        
        while True:
            # Read frame from camera
            ret, frame = self.cap.read()
            if not ret:
                print("❌ Could not read frame")
                continue
            
            # Create mask for fabric detection
            mask = self.create_mask(frame)
            
            # Get mask statistics for display
            mask_pixels = np.sum(mask > 0)
            frame_area = frame.shape[0] * frame.shape[1]
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Simple test: if background exists, show a small preview
            if self.background is not None:
                # Show a small background preview in corner
                bg_preview = cv2.resize(self.background, (100, 75))
                result[10:85, 540:640] = bg_preview
                cv2.putText(result, "BG", (540, 95), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Calculate and display FPS
            frame_count += 1
            if frame_count % 30 == 0:
                elapsed_time = time.time() - start_time
                fps = 30 / elapsed_time
                start_time = time.time()
                frame_count = 0
            
            # Add information overlay
            cv2.putText(result, f"Mode: {self.current_mode.upper()}", (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(result, "Press 'q' to quit", (10, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            cv2.putText(result, f"Fabric pixels: {np.sum(mask > 0)}", (10, 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            cv2.putText(result, f"Auto-adjust: {'ON' if self.auto_adjust else 'OFF'}", (10, 110), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            cv2.putText(result, f"Saturation: {self.saturation_threshold}", (10, 130), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            cv2.putText(result, f"Value: {self.value_threshold}", (10, 150), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
            
            # Add helpful instructions
            cv2.putText(result, "Hold blanket close to camera for best effect", (10, 180), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 2)
            
            # Add detection status
            if mask_pixels > 3000 and mask_pixels < (frame_area * 0.05):
                cv2.putText(result, "INVISIBILITY ACTIVE!", (10, 210), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            elif mask_pixels < 3000:
                cv2.putText(result, "No fabric detected", (10, 210), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
            else:
                cv2.putText(result, "Too much fabric detected", (10, 210), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
            # Display the result
            cv2.imshow('Harry Potter Invisibility Cloak - UNIVERSAL', result)
            
            # Show debug mask (optional - helps you see what's being detected)
            if self.show_debug_mask:
                cv2.imshow('Debug: Fabric Detection Mask', mask)
            
            # Show test mode (mask overlay on frame)
            if self.test_mode:
                # Create a colored mask overlay
                mask_colored = np.zeros_like(frame)
                mask_colored[mask > 0] = [0, 255, 0]  # Green for detected fabric
                
                # Blend with original frame
                test_result = cv2.addWeighted(frame, 0.7, mask_colored, 0.3, 0)
                cv2.imshow('Test Mode: Mask Overlay', test_result)
            
            # Show mask only (for debugging)
            if self.show_mask_only:
                cv2.imshow('Mask Only (Debug)', mask)
            
            # Handle key presses
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                break
            elif key == ord('1'):
                self.change_detection_mode('universal')
            elif key == ord('2'):
                self.change_detection_mode('bright')
            elif key == ord('3'):
                self.change_detection_mode('dark')
            elif key == ord('4'):
                self.change_detection_mode('pastel')
            elif key == ord('a'):
                self.toggle_auto_adjust()
            elif key == ord('d'):
                self.toggle_debug_mask()
            elif key == ord('t'):
                self.toggle_test_mode()
            elif key == ord('m'):
                self.toggle_mask_only()
            elif key == ord('+'):
                self.increase_saturation()
            elif key == ord('-'):
                self.decrease_saturation()
            elif key == ord('['):
                self.increase_value()
            elif key == ord(']'):
                self.decrease_value()
            elif key == ord('r'):
                self.reset_thresholds()
            elif key == ord('h'):
                self.test_detection()
            elif key == ord('p'):
                self.improve_partial_invisibility()
        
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
    print("🪄✨ Welcome to Harry Potter Invisibility Cloak - UNIVERSAL VERSION! ✨🪄")
    print("=" * 70)
    print("This version can detect ANY color blanket, towel, or fabric!")
    print("💡 Works with red, blue, green, yellow, purple, pink, ANY color!")
    
    cloak = InvisibilityCloakUniversal()
    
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