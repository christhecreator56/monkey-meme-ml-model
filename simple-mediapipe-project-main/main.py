"""
Dual Movement Detection Meme Display
A MediaPipe + OpenCV application that detects:
1. Index finger pointing
2. Both hands raised
and displays different meme images accordingly.

See TUTORIAL.md for detailed explanations
"""

import cv2
import mediapipe as mp
import numpy as np
import os

# ============================================================================
# CONFIGURATION SETTINGS
# ============================================================================

# Window settings - approximately half monitor size (1920x1080 / 2)
WINDOW_WIDTH = 960
WINDOW_HEIGHT = 720

# Tongue detection threshold - adjust this value to change sensitivity
# Higher value = less sensitive (requires wider mouth opening)
# Lower value = more sensitive (detects smaller mouth openings)
# Recommended range: 0.02 - 0.05
TONGUE_OUT_THRESHOLD = 0.03

# ============================================================================
# MEDIAPIPE INITIALIZATION
# ============================================================================

# Initialize MediaPipe Hands
# This creates a hand detection model that tracks 21 hand landmarks
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=2,               # We need to track up to 2 hands for both movements
    min_detection_confidence=0.5,  # Confidence threshold for initial detection
    min_tracking_confidence=0.5    # Confidence threshold for tracking
)

def is_index_finger_pointing(hand_landmarks):
    """
    Detect if index finger is pointing by analyzing hand landmarks.
    
    This function uses MediaPipe Hands landmarks to determine if the
    index finger is extended and pointing.
    
    Key landmarks used:
    - Landmark #8: Index finger tip
    - Landmark #6: Index finger PIP joint
    - Landmark #5: Index finger MCP joint
    - Landmark #4: Thumb tip (for reference)
    
    MediaPipe provides 21 hand landmarks. See the landmark map:
    https://google.github.io/mediapipe/solutions/hands.html
    
    Args:
        hand_landmarks: MediaPipe hand landmarks object containing 21 3D points
        
    Returns:
        bool: True if index finger appears to be pointing, False otherwise
    """
    
    # Get index finger landmarks (normalized coordinates 0.0 to 1.0)
    index_tip = hand_landmarks.landmark[8]      # Index finger tip
    index_pip = hand_landmarks.landmark[6]     # Index finger PIP joint
    index_mcp = hand_landmarks.landmark[5]     # Index finger MCP joint
    thumb_tip = hand_landmarks.landmark[4]     # Thumb tip (for reference)
    
    # Calculate if index finger is extended
    # Index finger is considered pointing if:
    # 1. Index tip is higher than PIP joint (finger is extended)
    # 2. Index tip is higher than MCP joint (finger is extended)
    # 3. Index tip is higher than thumb tip (index is more extended than thumb)
    
    index_extended = (index_tip.y < index_pip.y and 
                     index_tip.y < index_mcp.y and 
                     index_tip.y < thumb_tip.y)
    
    # Optional: Print for debugging/calibration
    # Uncomment the line below to see finger extension values in real-time
    # print(f"Index finger extended: {index_extended}")
    
    return index_extended

def is_hand_raised(hand_landmarks):
    """
    Detect if a hand is raised by analyzing hand landmarks.
    
    This function uses MediaPipe Hands landmarks to determine if a hand
    is raised above a certain threshold (indicating the person is raising their hand).
    
    Key landmarks used:
    - Landmark #9: Middle finger MCP joint (center of hand)
    - Landmark #0: Wrist (reference point)
    
    MediaPipe provides 21 hand landmarks. See the landmark map:
    https://google.github.io/mediapipe/solutions/hands.html
    
    Args:
        hand_landmarks: MediaPipe hand landmarks object containing 21 3D points
        
    Returns:
        bool: True if hand appears to be raised, False otherwise
    """
    
    # Get hand landmarks (normalized coordinates 0.0 to 1.0)
    middle_mcp = hand_landmarks.landmark[9]    # Middle finger MCP joint (center of hand)
    wrist = hand_landmarks.landmark[0]          # Wrist (reference point)
    
    # Calculate if hand is raised
    # Hand is considered raised if the center of the hand (middle MCP) 
    # is significantly higher than the wrist
    hand_raised = middle_mcp.y < (wrist.y - 0.1)  # 0.1 is the threshold for "raised"
    
    # Optional: Print for debugging/calibration
    # Uncomment the line below to see hand position values in real-time
    # print(f"Hand raised: {hand_raised}, Middle MCP Y: {middle_mcp.y:.3f}, Wrist Y: {wrist.y:.3f}")
    
    return hand_raised

def main():
    """
    Main application loop.
    
    This function:
    1. Loads the meme images
    2. Initializes the webcam
    3. Creates display windows
    4. Runs the main detection loop
    5. Handles cleanup on exit
    """
    
    # ========================================================================
    # STEP 1: Load and prepare meme images
    # ========================================================================
    
    print("=" * 60)
    print("Dual Movement Detection Meme Display")
    print("=" * 60)
    
    # Check if required image files exist
    if not os.path.exists('images.jpg'):
        print("\n[ERROR] images.jpg not found!")
        print("Please add this image to the project directory.")
        print("This image is displayed when finger is NOT pointing.")
        return
    
    if not os.path.exists('appletongue.png'):
        print("\n[ERROR] appletongue.png not found!")
        print("Please add this image to the project directory.")
        print("This image is displayed when index finger IS pointing.")
        return
    
    if not os.path.exists('Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png'):
        print("\n[ERROR] Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png not found!")
        print("Please add this image to the project directory.")
        print("This image is displayed when BOTH hands ARE raised.")
        return
    
    # Load images using OpenCV (images are loaded in BGR format)
    apple_img = cv2.imread('images.jpg')
    appletongue_img = cv2.imread('appletongue.png')
    gemini_img = cv2.imread('Gemini_Generated_Image_dbhh73dbhh73dbhh (1).png')
    
    # Verify images loaded successfully
    if apple_img is None or appletongue_img is None or gemini_img is None:
        print("\n[ERROR] Could not load meme images.")
        print("Please check that the files are valid image files.")
        return
    
    print("[OK] Meme images loaded successfully!")
    
    # Resize images to fit the output window
    # This ensures consistent display regardless of original image size
    apple_img = cv2.resize(apple_img, (WINDOW_WIDTH, WINDOW_HEIGHT))
    appletongue_img = cv2.resize(appletongue_img, (WINDOW_WIDTH, WINDOW_HEIGHT))
    gemini_img = cv2.resize(gemini_img, (WINDOW_WIDTH, WINDOW_HEIGHT))
    
    # ========================================================================
    # STEP 2: Initialize webcam
    # ========================================================================
    
    # Open the default webcam (index 0)
    # If you have multiple cameras, try changing 0 to 1, 2, etc.
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("\n[ERROR] Could not open webcam.")
        print("Please check:")
        print("  - Webcam is connected")
        print("  - No other application is using the webcam")
        print("  - Webcam permissions are enabled")
        return
    
    # Set webcam resolution (may not match exactly depending on hardware)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, WINDOW_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, WINDOW_HEIGHT)
    
    print("[OK] Webcam initialized successfully!")
    
    # ========================================================================
    # STEP 3: Create display windows
    # ========================================================================
    
    # Create two windows: one for camera input, one for meme output
    cv2.namedWindow('Camera Input', cv2.WINDOW_NORMAL)
    cv2.namedWindow('Meme Output', cv2.WINDOW_NORMAL)
    
    # Set window sizes
    cv2.resizeWindow('Camera Input', WINDOW_WIDTH, WINDOW_HEIGHT)
    cv2.resizeWindow('Meme Output', WINDOW_WIDTH, WINDOW_HEIGHT)
    
    print("\n" + "=" * 60)
    print("[OK] Application started successfully!")
    print("=" * 60)
    print("\n[CAMERA] Windows opened")
    print("[MOVEMENTS] Try these movements:")
    print("  - Point your index finger → appletongue.png")
    print("  - Raise both hands → Gemini image")
    print("[QUIT] Press 'q' to quit\n")
    
    # Default state - start with normal apple image
    current_meme = apple_img.copy()
    
    # ========================================================================
    # STEP 4: Main detection loop
    # ========================================================================
    
    while True:
        # Read a frame from the webcam
        ret, frame = cap.read()
        
        # Check if frame was captured successfully
        if not ret:
            print("\n[ERROR] Could not read frame from webcam.")
            break
        
        # Flip frame horizontally for mirror effect (makes it easier to use)
        # Without this, moving left would make the image move right
        frame = cv2.flip(frame, 1)
        
        # Ensure frame matches our target window size
        frame = cv2.resize(frame, (WINDOW_WIDTH, WINDOW_HEIGHT))
        
        # Convert BGR (OpenCV format) to RGB (MediaPipe format)
        # OpenCV uses BGR color order, but MediaPipe expects RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Process the frame with MediaPipe Hands
        # This detects hands and returns 21 hand landmarks per hand
        results = hands.process(rgb_frame)
        
        # ====================================================================
        # Detect both movements: index finger pointing OR both hands raised
        # ====================================================================
        
        if results.multi_hand_landmarks:
            num_hands = len(results.multi_hand_landmarks)
            
            if num_hands >= 2:
                # Both hands detected! Check if both are raised
                hands_raised_count = 0
                for hand_landmarks in results.multi_hand_landmarks:
                    if is_hand_raised(hand_landmarks):
                        hands_raised_count += 1
                
                if hands_raised_count >= 2:
                    # Both hands raised detected - show Gemini image
                    current_meme = gemini_img.copy()
                    
                    # Add visual indicator on camera feed (green text)
                    cv2.putText(frame, "BOTH HANDS RAISED!", (10, 50), 
                              cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
                else:
                    # Not both hands raised - check for index finger pointing
                    index_finger_detected = False
                    for hand_landmarks in results.multi_hand_landmarks:
                        if is_index_finger_pointing(hand_landmarks):
                            index_finger_detected = True
                            break
                    
                    if index_finger_detected:
                        # Index finger pointing detected - show appletongue image
                        current_meme = appletongue_img.copy()
                        cv2.putText(frame, "INDEX FINGER POINTING!", (10, 50), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
                    else:
                        # No special movement detected - show normal meme
                        current_meme = apple_img.copy()
                        cv2.putText(frame, f"Only {hands_raised_count} hand(s) raised", (10, 50), 
                                  cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            else:
                # Only one hand detected - check for index finger pointing
                index_finger_detected = False
                for hand_landmarks in results.multi_hand_landmarks:
                    if is_index_finger_pointing(hand_landmarks):
                        index_finger_detected = True
                        break
                
                if index_finger_detected:
                    # Index finger pointing detected - show appletongue image
                    current_meme = appletongue_img.copy()
                    cv2.putText(frame, "INDEX FINGER POINTING!", (10, 50), 
                              cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)
                else:
                    # No finger pointing - show normal meme
                    current_meme = apple_img.copy()
                    cv2.putText(frame, "No finger pointing detected", (10, 50), 
                              cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        else:
            # No hands detected in frame
            current_meme = apple_img.copy()
            
            # Add warning text (red text)
            cv2.putText(frame, "No hands detected", (10, 50), 
                      cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        # ====================================================================
        # Display windows
        # ====================================================================
        
        # Show camera feed with detection status
        cv2.imshow('Camera Input', frame)
        
        # Show current meme image
        cv2.imshow('Meme Output', current_meme)
        
        # ====================================================================
        # Handle keyboard input
        # ====================================================================
        
        # Wait 1ms for key press, check if 'q' was pressed
        # The & 0xFF is needed for compatibility with some systems
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("\n[QUIT] Quitting application...")
            break
    
    # ========================================================================
    # STEP 5: Cleanup and exit
    # ========================================================================
    
    # Release webcam
    cap.release()
    
    # Close all OpenCV windows
    cv2.destroyAllWindows()
    
    # Close MediaPipe Hands
    hands.close()
    
    print("[OK] Application closed successfully.")
    print("Thanks for using Dual Movement Detection Meme Display!\n")

if __name__ == "__main__":
    main()

