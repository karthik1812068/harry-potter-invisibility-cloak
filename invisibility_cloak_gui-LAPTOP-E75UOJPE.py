import cv2
import numpy as np
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
import threading
import time

class InvisibilityCloakGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🌟 Harry Potter Invisibility Cloak 🌟")
        self.root.geometry("1200x800")
        self.root.configure(bg='#2c3e50')
        
        # Initialize variables
        self.cap = None
        self.background = None
        self.is_running = False
        self.is_capturing = False
        self.current_frame = None
        
        # HSV color ranges for red cloak detection
        self.lower_red1 = np.array([0, 100, 100])
        self.upper_red1 = np.array([10, 255, 255])
        self.lower_red2 = np.array([160, 100, 100])
        self.upper_red2 = np.array([180, 255, 255])
        
        # Kernel for morphological operations
        self.kernel = np.ones((5, 5), np.uint8)
        
        # Create GUI elements
        self.create_widgets()
        
    def create_widgets(self):
        """Create and arrange GUI widgets"""
        # Main title
        title_label = tk.Label(
            self.root, 
            text="🌟 HARRY POTTER INVISIBILITY CLOAK 🌟",
            font=("Arial", 24, "bold"),
            bg='#2c3e50',
            fg='#ecf0f1'
        )
        title_label.pack(pady=20)
        
        # Control frame
        control_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=2)
        control_frame.pack(pady=10, padx=20, fill='x')
        
        # Camera controls
        camera_frame = tk.LabelFrame(control_frame, text="Camera Controls", bg='#34495e', fg='#ecf0f1')
        camera_frame.pack(side='left', padx=10, pady=10, fill='x', expand=True)
        
        self.start_btn = tk.Button(
            camera_frame,
            text="Start Camera",
            command=self.start_camera,
            bg='#27ae60',
            fg='white',
            font=("Arial", 12, "bold"),
            width=15
        )
        self.start_btn.pack(side='left', padx=5, pady=5)
        
        self.capture_bg_btn = tk.Button(
            camera_frame,
            text="Capture Background",
            command=self.capture_background,
            bg='#f39c12',
            fg='white',
            font=("Arial", 12, "bold"),
            width=15,
            state='disabled'
        )
        self.capture_bg_btn.pack(side='left', padx=5, pady=5)
        
        self.start_effect_btn = tk.Button(
            camera_frame,
            text="Start Invisibility Effect",
            command=self.start_invisibility_effect,
            bg='#e74c3c',
            fg='white',
            font=("Arial", 12, "bold"),
            width=15,
            state='disabled'
        )
        self.start_effect_btn.pack(side='left', padx=5, pady=5)
        
        self.stop_btn = tk.Button(
            camera_frame,
            text="Stop",
            command=self.stop_application,
            bg='#95a5a6',
            fg='white',
            font=("Arial", 12, "bold"),
            width=15,
            state='disabled'
        )
        self.stop_btn.pack(side='left', padx=5, pady=5)
        
        # Settings frame
        settings_frame = tk.LabelFrame(control_frame, text="Color Settings", bg='#34495e', fg='#ecf0f1')
        settings_frame.pack(side='right', padx=10, pady=10, fill='x', expand=True)
        
        # Red color range sliders
        tk.Label(settings_frame, text="Red Range 1 (H):", bg='#34495e', fg='#ecf0f1').pack(anchor='w')
        self.h1_scale = tk.Scale(
            settings_frame,
            from_=0, to=180,
            orient='horizontal',
            bg='#34495e',
            fg='#ecf0f1',
            highlightthickness=0
        )
        self.h1_scale.set(10)
        self.h1_scale.pack(fill='x')
        
        tk.Label(settings_frame, text="Red Range 2 (H):", bg='#34495e', fg='#ecf0f1').pack(anchor='w')
        self.h2_scale = tk.Scale(
            settings_frame,
            from_=0, to=180,
            orient='horizontal',
            bg='#34495e',
            fg='#ecf0f1',
            highlightthickness=0
        )
        self.h2_scale.set(160)
        self.h2_scale.pack(fill='x')
        
        # Video display frame
        video_frame = tk.Frame(self.root, bg='#2c3e50')
        video_frame.pack(pady=20, fill='both', expand=True)
        
        # Original video
        original_label = tk.Label(video_frame, text="Original Video", font=("Arial", 14, "bold"), bg='#2c3e50', fg='#ecf0f1')
        original_label.pack()
        
        self.original_video = tk.Label(video_frame, bg='black', width=400, height=300)
        self.original_video.pack(side='left', padx=10)
        
        # Processed video
        processed_label = tk.Label(video_frame, text="Invisibility Effect", font=("Arial", 14, "bold"), bg='#2c3e50', fg='#ecf0f1')
        processed_label.pack()
        
        self.processed_video = tk.Label(video_frame, bg='black', width=400, height=300)
        self.processed_video.pack(side='right', padx=10)
        
        # Instructions
        instructions_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=2)
        instructions_frame.pack(pady=10, padx=20, fill='x')
        
        instructions_text = """
        Instructions:
        1. Click 'Start Camera' to initialize your webcam
        2. Move any red cloth/cloak out of view and click 'Capture Background'
        3. Click 'Start Invisibility Effect' to begin the magic!
        4. Wave your red cloak in front of the camera to see it become invisible
        5. Use the color sliders to adjust detection sensitivity if needed
        6. Click 'Stop' to end the application
        """
        
        instructions_label = tk.Label(
            instructions_frame,
            text=instructions_text,
            font=("Arial", 10),
            bg='#34495e',
            fg='#ecf0f1',
            justify='left'
        )
        instructions_label.pack(pady=10, padx=10)
        
    def start_camera(self):
        """Initialize the webcam"""
        try:
            self.cap = cv2.VideoCapture(0)
            if not self.cap.isOpened():
                messagebox.showerror("Error", "Could not open webcam!")
                return
                
            self.capture_bg_btn.config(state='normal')
            self.start_btn.config(state='disabled')
            messagebox.showinfo("Success", "Camera started successfully!")
            
            # Start camera preview
            self.preview_camera()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start camera: {str(e)}")
    
    def preview_camera(self):
        """Show camera preview"""
        if self.cap and not self.is_capturing:
            ret, frame = self.cap.read()
            if ret:
                # Resize frame for display
                frame = cv2.resize(frame, (400, 300))
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Convert to PIL Image and then to PhotoImage
                pil_image = Image.fromarray(frame)
                photo = ImageTk.PhotoImage(pil_image)
                
                self.original_video.config(image=photo)
                self.original_video.image = photo
                
                # Schedule next preview frame
                self.root.after(30, self.preview_camera)
    
    def capture_background(self):
        """Capture the static background"""
        if not self.cap:
            messagebox.showerror("Error", "Camera not started!")
            return
            
        self.is_capturing = True
        self.capture_bg_btn.config(state='disabled')
        
        # Capture background
        ret, frame = self.cap.read()
        if ret:
            self.background = frame.copy()
            self.start_effect_btn.config(state='normal')
            messagebox.showinfo("Success", "Background captured successfully!")
        else:
            messagebox.showerror("Error", "Failed to capture background!")
            
        self.is_capturing = False
    
    def start_invisibility_effect(self):
        """Start the invisibility effect"""
        if self.background is None:
            messagebox.showerror("Error", "Please capture background first!")
            return
            
        self.is_running = True
        self.start_effect_btn.config(state='disabled')
        self.stop_btn.config(state='normal')
        
        # Start effect in separate thread
        self.effect_thread = threading.Thread(target=self.run_invisibility_effect)
        self.effect_thread.daemon = True
        self.effect_thread.start()
    
    def run_invisibility_effect(self):
        """Main invisibility effect loop"""
        while self.is_running and self.cap:
            ret, frame = self.cap.read()
            if not ret:
                continue
                
            # Update color ranges from sliders
            self.lower_red1[0] = 0
            self.upper_red1[0] = self.h1_scale.get()
            self.lower_red2[0] = self.h2_scale.get()
            self.upper_red2[0] = 180
            
            # Create mask for red cloak
            mask = self.create_mask(frame)
            
            # Apply invisibility effect
            result = self.apply_invisibility_effect(frame, mask)
            
            # Update GUI (must be done in main thread)
            self.root.after(0, self.update_video_displays, frame, result, mask)
            
            time.sleep(0.03)  # ~30 FPS
    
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
        """Apply the invisibility effect"""
        # Create inverse mask
        mask_inv = cv2.bitwise_not(mask)
        
        # Extract background and foreground
        background = cv2.bitwise_and(self.background, self.background, mask=mask)
        foreground = cv2.bitwise_and(frame, frame, mask=mask_inv)
        
        # Combine background and foreground
        result = cv2.add(background, foreground)
        
        return result
    
    def update_video_displays(self, original_frame, processed_frame, mask):
        """Update video displays in the GUI"""
        # Resize frames for display
        original_display = cv2.resize(original_frame, (400, 300))
        processed_display = cv2.resize(processed_frame, (400, 300))
        
        # Convert to RGB for PIL
        original_display = cv2.cvtColor(original_display, cv2.COLOR_BGR2RGB)
        processed_display = cv2.cvtColor(processed_display, cv2.COLOR_BGR2RGB)
        
        # Convert to PIL Images
        original_pil = Image.fromarray(original_display)
        processed_pil = Image.fromarray(processed_display)
        
        # Convert to PhotoImages
        original_photo = ImageTk.PhotoImage(original_pil)
        processed_photo = ImageTk.PhotoImage(processed_pil)
        
        # Update labels
        self.original_video.config(image=original_photo)
        self.original_video.image = original_photo
        
        self.processed_video.config(image=processed_photo)
        self.processed_video.image = processed_photo
    
    def stop_application(self):
        """Stop the application"""
        self.is_running = False
        self.is_capturing = False
        
        if self.cap:
            self.cap.release()
            self.cap = None
        
        # Reset button states
        self.start_btn.config(state='normal')
        self.capture_bg_btn.config(state='disabled')
        self.start_effect_btn.config(state='disabled')
        self.stop_btn.config(state='disabled')
        
        # Clear video displays
        self.original_video.config(image='')
        self.processed_video.config(image='')
        
        messagebox.showinfo("Info", "Application stopped!")
    
    def on_closing(self):
        """Handle window closing"""
        self.stop_application()
        self.root.destroy()

def main():
    """Main function"""
    root = tk.Tk()
    app = InvisibilityCloakGUI(root)
    
    # Set closing protocol
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    
    # Start the GUI
    root.mainloop()

if __name__ == "__main__":
    main()


