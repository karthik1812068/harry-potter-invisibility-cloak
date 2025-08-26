# 🌟 Harry Potter Invisibility Cloak 🌟

A magical computer vision application that makes red cloth/cloaks invisible in real-time video by blending them with a captured background, inspired by the famous invisibility cloak from Harry Potter!

## ✨ Features

- **Real-time video processing** with webcam input
- **Advanced color detection** using HSV color space for accurate red cloak identification
- **Seamless background replacement** creating the invisibility effect
- **Multiple interface options**: GUI version with controls and simple command-line version
- **Adjustable color sensitivity** with real-time sliders
- **Background recapture** functionality for different environments
- **Smooth performance** optimized for real-time processing

## 🎯 How It Works

The application uses computer vision techniques to:

1. **Capture a static background** without the red cloak
2. **Detect red objects** in real-time video using HSV color segmentation
3. **Create masks** to identify cloak pixels
4. **Replace cloak areas** with the captured background
5. **Blend seamlessly** to create the invisibility effect

## 🛠️ Requirements

### Hardware
- Webcam (built-in or external)
- Red cloth/cloak for testing
- Good lighting conditions

### Software
- Python 3.7+
- Windows 10/11 (tested on Windows 10)

## 📦 Installation

1. **Clone or download** this project to your local machine

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Verify installation**:
   ```bash
   python -c "import cv2, numpy, PIL; print('All dependencies installed successfully!')"
   ```

## 🚀 Usage

### Option 1: GUI Version (Recommended)

Run the enhanced GUI version with full controls:

```bash
python invisibility_cloak_gui.py
```

**Features:**
- Start/Stop camera controls
- Background capture button
- Real-time color adjustment sliders
- Side-by-side video comparison
- Professional interface

### Option 2: Command-Line Version

Run the simple command-line version:

```bash
python simple_cloak.py
```

**Features:**
- Keyboard-based controls
- Lightweight and fast
- Perfect for quick testing

### Option 3: Advanced Version

Run the full-featured version with additional controls:

```bash
python invisibility_cloak.py
```

## 🎮 Controls

### GUI Version
- **Start Camera**: Initialize webcam
- **Capture Background**: Store background image (move red cloak out of view first)
- **Start Invisibility Effect**: Begin the magic!
- **Stop**: End the application
- **Color Sliders**: Adjust red detection sensitivity

### Command-Line Version
- **'b'**: Capture/recapture background
- **'q'**: Quit application
- **'r'**: Recapture background (during effect)

## 📋 Step-by-Step Setup

1. **Prepare your environment**:
   - Find a red cloth, towel, or cloak
   - Ensure good, consistent lighting
   - Position yourself in front of the webcam

2. **Start the application**:
   - Choose your preferred version (GUI recommended)
   - Wait for camera initialization

3. **Capture background**:
   - Move the red cloak completely out of view
   - Click "Capture Background" or press 'b'
   - Verify the background is captured

4. **Begin the magic**:
   - Click "Start Invisibility Effect" or wait for automatic start
   - Wave your red cloak in front of the camera
   - Watch it become invisible!

## 🔧 Troubleshooting

### Common Issues

**Camera not working:**
- Ensure webcam is not used by other applications
- Check webcam permissions
- Try different camera index (change `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)`)

**Poor detection:**
- Adjust lighting conditions
- Use a bright, solid red cloth
- Modify color sensitivity with sliders
- Ensure background is well-lit and static

**Performance issues:**
- Close other applications using the webcam
- Reduce video resolution if needed
- Ensure good computer performance

### Performance Tips

- **Lighting**: Consistent, bright lighting works best
- **Cloth color**: Pure red fabrics work better than mixed colors
- **Background**: Simple, static backgrounds produce better results
- **Distance**: Keep the cloak at a reasonable distance from the camera

## 🧪 Technical Details

### Color Detection
- Uses HSV color space for robust red detection
- Handles red color wrapping (0-10° and 160-180° hue ranges)
- Morphological operations for noise reduction
- Median blur for smooth edges

### Image Processing Pipeline
1. BGR to HSV conversion
2. Dual-range color masking
3. Morphological operations (open/close)
4. Noise reduction
5. Background replacement
6. Image blending

### Performance Optimization
- Efficient NumPy operations
- Optimized frame processing
- Threading for GUI responsiveness
- Configurable frame rate

## 🎓 Learning Outcomes

This project demonstrates:
- **Real-time video processing** with OpenCV
- **Color segmentation** and masking techniques
- **Image blending** and composition
- **GUI development** with tkinter
- **Multi-threading** for responsive applications
- **Computer vision** fundamentals

## 🔮 Future Enhancements

Potential improvements:
- Support for different colors
- Multiple cloak detection
- Advanced background modeling
- Video recording capabilities
- Mobile app version
- AR integration

## 📚 Resources

- [OpenCV Documentation](https://docs.opencv.org/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Computer Vision Basics](https://opencv-python-tutroals.readthedocs.io/)

## 🤝 Contributing

Feel free to:
- Report bugs and issues
- Suggest new features
- Submit improvements
- Share your magical results!

## 📄 License

This project is open source and available under the MIT License.

## 🌟 Credits

Inspired by the magical world of Harry Potter and the power of computer vision to create real-world magic!

---

**Ready to become invisible? Start the application and let the magic begin!** ✨


