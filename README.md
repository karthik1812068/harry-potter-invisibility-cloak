# 🪄✨ Harry Potter Invisibility Cloak ✨🪄

A real-time invisibility effect using Python and OpenCV, inspired by the magical cloak from the Harry Potter series! This project detects a specific cloth color and replaces it with a captured background, creating the illusion that the cloth (and anything behind it) has vanished.

## 🎯 Features

- **Real-time Processing**: Smooth video processing with webcam input
- **Multi-color Support**: Detect red, green, or blue cloth
- **Background Capture**: Capture static background for seamless replacement
- **Adjustable Parameters**: Easy customization of color detection ranges
- **Smooth Masking**: Advanced morphological operations for clean edges
- **Performance Optimized**: Targets 30 FPS for smooth experience

## 🛠️ Tech Stack

- **Python 3.x**: Core programming language
- **OpenCV**: Real-time video processing and computer vision
- **NumPy**: Fast array operations and mathematical computations
- **Webcam**: Built-in or external camera for video input

## 📋 Prerequisites

- Python 3.7 or higher
- Webcam (built-in or external)
- Good lighting conditions for optimal color detection

## 🚀 Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd harry-potter-invisibility-cloak
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

   Or install manually:
   ```bash
   pip install opencv-python numpy
   ```

## 🎮 Usage

### Basic Usage

1. **Run the program**
   ```bash
   python invisibility_cloak.py
   ```

2. **Capture Background**
   - Stand out of the camera frame
   - Press `b` to capture the background
   - Make sure the background is clear and static

3. **Activate the Cloak**
   - Hold a cloth of the supported color (red, green, or blue)
   - The cloth will appear "invisible" showing the background behind it
   - Move around to see the magic in action!

### Controls

- **`b`**: Capture background (during setup)
- **`r`**: Switch to red cloth detection
- **`g`**: Switch to green cloth detection  
- **`b`**: Switch to blue cloth detection
- **`q`**: Quit the program

### Supported Colors

| Color | HSV Range | Best for |
|-------|-----------|----------|
| Red   | 0-10° & 160-180° | Red fabric, clothing |
| Green | 40-80° | Green cloth, fabric |
| Blue  | 100-130° | Blue materials |

## 🔧 Customization

### Adjusting Color Detection

You can modify the HSV color ranges in the `color_ranges` dictionary within the code:

```python
self.color_ranges = {
    'red': {
        'lower1': np.array([0, 100, 100]),    # Lower HSV bound
        'upper1': np.array([10, 255, 255]),   # Upper HSV bound
        'lower2': np.array([160, 100, 100]),  # Second range for red
        'upper2': np.array([180, 255, 255])
    },
    # Add more colors here...
}
```

### Performance Tuning

- **Resolution**: Modify `CAP_PROP_FRAME_WIDTH` and `CAP_PROP_FRAME_HEIGHT`
- **FPS**: Adjust `CAP_PROP_FPS` for different frame rates
- **Mask Quality**: Tune morphological operation kernel sizes

## 📁 Project Structure

```
harry-potter-invisibility-cloak/
├── invisibility_cloak.py    # Main application
├── requirements.txt          # Python dependencies
├── README.md                # This file
└── .gitignore              # Git ignore file
```

## 🎭 How It Works

1. **Background Capture**: The system captures a static background image
2. **Color Detection**: Uses HSV color space to detect the specified cloth color
3. **Mask Creation**: Creates a binary mask identifying cloth regions
4. **Morphological Processing**: Cleans up the mask using advanced operations
5. **Image Composition**: Replaces cloth regions with background pixels
6. **Real-time Display**: Shows the processed video stream

## 🎨 Advanced Features

### Morphological Operations
- **Opening**: Removes noise and small artifacts
- **Closing**: Fills small holes in the mask
- **Gaussian Blur**: Creates smooth edges for natural blending

### HSV Color Space
- **Hue**: Color type (0-180°)
- **Saturation**: Color intensity (0-255)
- **Value**: Brightness (0-255)

## 🐛 Troubleshooting

### Common Issues

1. **Camera not detected**
   - Check if webcam is properly connected
   - Ensure no other application is using the camera
   - Try changing camera index in `cv2.VideoCapture(0)`

2. **Poor color detection**
   - Improve lighting conditions
   - Adjust HSV ranges for your specific cloth
   - Ensure cloth color is distinct from background

3. **Low performance**
   - Reduce camera resolution
   - Close other applications
   - Check system resources

### Performance Tips

- Use good lighting for consistent color detection
- Keep background static and clear
- Avoid rapid movements for smoother processing
- Use solid-colored cloth for best results

## 🔮 Future Enhancements

- [ ] GUI sliders for real-time HSV adjustment
- [ ] Support for multiple cloth colors simultaneously
- [ ] Background video support (not just static images)
- [ ] Machine learning-based color detection
- [ ] Mobile app version
- [ ] AR/VR integration

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs and issues
- Suggest new features
- Submit pull requests
- Improve documentation

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgments

- Inspired by the magical world of Harry Potter
- Built with OpenCV and Python community tools
- Special thanks to computer vision researchers and developers

## 📞 Support

If you encounter any issues or have questions:
1. Check the troubleshooting section above
2. Review the code comments for implementation details
3. Open an issue on the project repository

---

**✨ Remember: The magic is real when you believe in it! ✨**

*"It does not do to dwell on dreams and forget to live." - Albus Dumbledore* 
