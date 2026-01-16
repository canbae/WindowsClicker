# ⚡ Auto Clicker Pro

A modern, user-friendly Windows auto-clicker application with unlimited speed and advanced features.

![Auto Clicker Pro](https://img.shields.io/badge/platform-Windows-blue)
![Python](https://img.shields.io/badge/python-3.7+-green)
![License](https://img.shields.io/badge/license-MIT-orange)

## ✨ Features

- 🪟 **Window Selection**: Choose target application from open windows
- ⚡ **Unlimited Speed**: Support for 1-1,000,000 clicks per second
- 🎯 **Precise Targeting**: Click at current mouse position
- ⌨️ **Hotkey Support**: Quick start/stop with F6
- 🎨 **Modern UI**: Dark theme with sleek, professional design
- 📦 **Standalone Executable**: No Python installation required

## � Quick Start

### Option 1: Use Pre-built Executable (Recommended)

1. Download `AutoClickerPro.exe` from the [Releases](../../releases) page
2. Run the executable - no installation needed!
3. Select your target window
4. Set clicking speed
5. Press **START** or **F6** to begin

### Option 2: Run from Source

1. Clone the repository:
```bash
git clone https://github.com/yourusername/auto-clicker-pro.git
cd auto-clicker-pro
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python auto_clicker.py
```

## 📖 Usage Guide

1. **Select Window**: Choose your target application from the window list
2. **Set Speed**: Enter clicks per second (1-1,000,000) or use preset buttons
3. **Position Mouse**: Move your mouse to the desired click location
4. **Start Clicking**: Click the START button or press F6
5. **Stop**: Press F6 again or click the STOP button

### ⌨️ Keyboard Shortcuts

- **F6**: Toggle auto-clicking on/off

## 🛠️ Building from Source

To create your own executable:

### Using the Build Script (Windows)
```batch
build.bat
```

### Manual Build
```bash
pip install pyinstaller
pyinstaller --clean auto_clicker.spec
```

The executable will be created in the `dist` folder.

## 📋 Requirements

### For Running the Executable
- Windows 10/11 (64-bit)

### For Running from Source
- Python 3.7 or higher
- Windows 10/11
- Dependencies (see `requirements.txt`):
  - pyautogui
  - PyGetWindow
  - keyboard
  - Pillow

## ⚠️ Important Notes

- **Administrator Rights**: Some applications may require running as administrator
- **Anti-Cheat**: Many games have anti-cheat systems that may block auto-clickers
- **Performance**: Very high speeds (10,000+ CPS) may impact system performance
- **Responsible Use**: Use this tool responsibly and in accordance with application terms of service

## 🎨 Screenshots

The application features a modern dark theme with an intuitive interface:
- Window selection list
- Speed presets (10, 100, 1K, 10K, 100K, 1M CPS)
- Real-time status indicator
- Clean, professional design

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚡ Project Structure

```
auto-clicker-pro/
├── dist/
│   └── AutoClickerPro.exe      # Standalone executable
├── auto_clicker.py             # Main application source
├── auto_clicker.spec           # PyInstaller configuration
├── build.bat                   # Build script
├── create_icon.py              # Icon generation utility
├── icon.ico                    # Application icon
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── LICENSE                     # MIT License
```

## 🐛 Known Issues

- Some applications may block automated clicking
- High CPS rates may not be achievable on all systems

## 💡 Future Enhancements

- [ ] Click pattern recording and playback
- [ ] Multiple click locations
- [ ] Customizable hotkeys
- [ ] Click interval randomization
- [ ] Profile saving/loading

## � Contact

For questions, issues, or suggestions, please open an issue on GitHub.

---

**Disclaimer**: This tool is for educational and productivity purposes. Users are responsible for ensuring their use complies with applicable terms of service and laws.
