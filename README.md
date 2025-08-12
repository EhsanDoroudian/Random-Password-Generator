# 🔐 Password Generator

A modern, user-friendly password generator application built with Python and Tkinter. Generate secure, customizable passwords with a clean and intuitive interface.

## ✨ Features

- **🔒 Secure Password Generation**: Creates strong passwords using multiple character types
- **⚙️ Customizable Options**: Choose which character types to include:
  - Uppercase letters (A-Z)
  - Lowercase letters (a-z) 
  - Numbers (0-9)
  - Symbols (!@#$%^&*)
  - Spaces
- **📏 Flexible Length**: Generate passwords from 4 to 20 characters
- **🎨 Clean Interface**: Simple, intuitive design with your preferred styling
- **⌨️ Keyboard Shortcuts**: Quick access to common functions
- **💾 Password History**: Automatically saves generated passwords with timestamps
- **🚀 Standalone Executable**: No Python installation required

## 🖼️ Screenshots

The application features a clean interface with:
- Blue Yes/No buttons for character type selection
- Light colored action buttons (run, reset, quit)
- Real-time status updates
- Password display with highlighting
- Professional styling throughout

## 🚀 Quick Start

### Option 1: Run the Executable (Recommended)
```bash
# Build the executable locally
pyinstaller --onefile --windowed --name PasswordGenerator --add-data "generate_password_functions.py:." --add-data "errors.py:." main.py

# Then run it
./dist/PasswordGenerator
```

### Option 2: Run from Source
```bash
# Clone the repository
git clone https://github.com/yourusername/password-generator.git
cd password-generator

# Install dependencies (if needed)
pip install tkinter

# Run the application
python main.py
```

## 🎯 How to Use

1. **Select Character Types**: Use the Yes/No buttons to choose which character types to include
2. **Set Password Length**: Enter desired length (4-20 characters) in the length field
3. **Generate Password**: Click "run" or press Enter
4. **View Result**: Your generated password appears in the display area
5. **Save & Repeat**: Password is automatically saved to `passwords.txt`

## ⌨️ Keyboard Shortcuts

- **Enter**: Generate new password
- **Q**: Quit application
- **R**: Reset/restart application

## 🏗️ Project Structure

```
PasswordGenerator/
├── main.py                      # Main application file
├── generate_password_functions.py # Password generation logic
├── errors.py                    # Custom exception classes
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## 🔧 Technical Details

### Dependencies
- **Python 3.6+** (for source code)
- **tkinter** (usually included with Python)
- **No external packages required**

### Password Generation Algorithm
- Random selection from enabled character types
- Ensures at least one character type is selected
- Configurable length with validation
- Secure random number generation

### Build Information
- **Executable**: Created with PyInstaller
- **Size**: ~12MB standalone executable
- **Platform**: Linux (can be built for other platforms)

## 🎨 Design Philosophy

This application maintains a **simple, clean aesthetic** with:
- **Minimal color palette**: Blue accents, light backgrounds
- **Consistent spacing**: Well-organized grid layout
- **Professional appearance**: Clean buttons and labels
- **User-friendly interface**: Intuitive controls and feedback

## 🔒 Security Features

- **Local Generation**: All passwords generated locally
- **No Network**: Completely offline application
- **Secure Random**: Uses Python's secure random module
- **Input Validation**: Prevents malicious input
- **Local Storage**: Passwords saved locally with timestamps

## 🚧 Future Enhancements

- [ ] Password strength indicator
- [ ] Custom character set support
- [ ] Export functionality (CSV, JSON)
- [ ] Theme customization
- [ ] Password history viewer
- [ ] Clipboard integration
- [ ] Multiple password generation
- [ ] Profile saving/loading

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Submit issues and feature requests
- Fork the repository
- Create pull requests
- Improve documentation

## 📞 Support

If you encounter any issues:
1. Check the [Issues](https://github.com/yourusername/password-generator/issues) page
2. Create a new issue with detailed information
3. Include your operating system and Python version

## 🎉 Acknowledgments

- Built with Python and Tkinter
- Icons from the image directory
- Community feedback and suggestions

---

**Note**: This application generates passwords locally and does not transmit any data over the network. All generated passwords are stored locally in the `passwords.txt` file.

**Happy Password Generating! 🔐✨**
