# Dual Movement Detection Meme Display

A MediaPipe + OpenCV application that detects hand movements and displays different meme images accordingly.

## Features

This application detects two types of movements:
1. **Index finger pointing** → Shows `appletongue.png`
2. **Both hands raised** → Shows `Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png`
3. **Default** → Shows `images.jpg`

## Prerequisites

- Python 3.11 (required for MediaPipe compatibility)
- Webcam/Camera access
- Windows 10/11 (tested on Windows)

## Setup Instructions

### Step 1: Install Python 3.11

#### Option A: Download from Python.org
1. Go to [python.org/downloads](https://www.python.org/downloads/)
2. Download Python 3.11.x for Windows
3. **IMPORTANT**: During installation, check "Add Python to PATH"
4. Verify installation by opening Command Prompt and running:
   ```cmd
   python --version
   ```
   Should show: `Python 3.11.x`

#### Option B: Using Microsoft Store
1. Open Microsoft Store
2. Search for "Python 3.11"
3. Install the official Python 3.11 package
4. Verify installation:
   ```cmd
   python --version
   ```

### Step 2: Create Virtual Environment

1. **Open Command Prompt or PowerShell** as Administrator
2. **Navigate to the project directory**:
   ```cmd
   cd C:\Users\[YourUsername]\Downloads\simple-mediapipe-project-main\simple-mediapipe-project-main
   ```
3. **Create virtual environment**:
   ```cmd
   python -m venv venv311
   ```
4. **Activate the virtual environment**:
   
   **For Command Prompt:**
   ```cmd
   venv311\Scripts\activate
   ```
   
   **For PowerShell:**
   ```powershell
   venv311\Scripts\Activate.ps1
   ```
   
   **If PowerShell execution policy error occurs:**
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   venv311\Scripts\Activate.ps1
   ```

5. **Verify activation** (you should see `(venv311)` in your prompt):
   ```cmd
   python --version
   ```

### Step 3: Install Required Packages

With the virtual environment activated, install the required packages:

```cmd
pip install mediapipe>=0.10.0
pip install opencv-python>=4.8.0
pip install numpy>=1.24.0,<2.0.0
```

**Or install all at once:**
```cmd
pip install -r requirements.txt
```

### Step 4: Verify Installation

Test that all packages are installed correctly:

```cmd
python -c "import cv2; print('OpenCV version:', cv2.__version__)"
python -c "import mediapipe; print('MediaPipe version:', mediapipe.__version__)"
python -c "import numpy; print('NumPy version:', numpy.__version__)"
```

## Running the Application

### Method 1: Using Python Directly

1. **Activate virtual environment** (if not already active):
   ```cmd
   venv311\Scripts\activate
   ```

2. **Run the application**:
   ```cmd
   python main.py
   ```

### Method 2: Using the Batch File (Windows)

1. **Double-click** `run.bat` in the project folder
2. **Or run from command line**:
   ```cmd
   run.bat
   ```

## Usage Instructions

1. **Launch the application** using one of the methods above
2. **Two windows will open**:
   - **Camera Input**: Shows your live camera feed with detection status
   - **Meme Output**: Shows the appropriate image based on your movements

3. **Try these movements**:
   - **Point your index finger** → Shows `appletongue.png`
   - **Raise both hands** → Shows `Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png`
   - **Default** → Shows `images.jpg`

4. **Status messages** will appear on the camera feed:
   - "INDEX FINGER POINTING!" (green text)
   - "BOTH HANDS RAISED!" (green text)
   - Various status messages (yellow/red text)

5. **To quit**: Press 'q' in either window or Ctrl+C in the terminal

## Troubleshooting

### Common Issues

#### 1. "ModuleNotFoundError: No module named 'cv2'"
**Solution**: Make sure the virtual environment is activated:
```cmd
venv311\Scripts\activate
```

#### 2. "Python 3.11 not found"
**Solution**: Install Python 3.11 and add it to PATH during installation

#### 3. "Could not open webcam"
**Solutions**:
- Check if webcam is connected
- Close other applications using the webcam
- Check webcam permissions in Windows Settings

#### 4. "Could not load meme images"
**Solution**: Make sure these files exist in the project directory:
- `images.jpg`
- `appletongue.png`
- `Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png`

#### 5. PowerShell Execution Policy Error
**Solution**:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Performance Tips

- **Good lighting** improves hand detection accuracy
- **Keep hands visible** in the camera frame
- **Point index finger clearly** for better detection
- **Raise both hands above shoulders** for "both hands raised" detection

## File Structure

```
simple-mediapipe-project-main/
├── main.py                                    # Main application file
├── requirements.txt                           # Python package requirements
├── run.bat                                    # Windows batch file to run the app
├── README.md                                  # This file
├── images.jpg                                 # Default image (when no movement)
├── appletongue.png                           # Image for index finger pointing
├── Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png  # Image for both hands raised
└── venv311/                                  # Virtual environment (created during setup)
```

## Technical Details

- **Framework**: MediaPipe Hands + OpenCV
- **Python Version**: 3.11+ (required for MediaPipe compatibility)
- **Camera Resolution**: 960x720 (adjustable in code)
- **Detection Models**: 
  - Hand landmarks (21 points per hand)
  - Index finger extension detection
  - Hand raising detection

## Customization

You can modify the application by editing `main.py`:

- **Window size**: Change `WINDOW_WIDTH` and `WINDOW_HEIGHT`
- **Detection sensitivity**: Adjust thresholds in detection functions
- **Images**: Replace the image files with your own
- **Detection logic**: Modify the movement detection algorithms

## Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all requirements are installed correctly
3. Make sure Python 3.11 is being used
4. Check that the virtual environment is activated

## License

This project is open source. See LICENSE file for details.