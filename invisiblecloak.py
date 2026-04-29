import cv2
import numpy as np

cap = cv2.VideoCapture(0)

# Load background image
background = cv2.imread('./image.jpg')

if background is None:
    print("Error: Background image not found!")
    exit()

while cap.isOpened():

    ret, current_frame = cap.read()
    if not ret:
        break

    # Flip for mirror view (recommended)
    #current_frame = cv2.flip(current_frame, 1)

    # Resize background to match frame size (IMPORTANT FIX)
    background_resized = cv2.resize(background, (current_frame.shape[1], current_frame.shape[0]))

    # Convert to HSV
    hsv_frame = cv2.cvtColor(current_frame, cv2.COLOR_BGR2HSV)

    # violet

    lower_violet = np.array([125, 50, 50])
    upper_violet = np.array([155, 255, 255])

    mask = cv2.inRange(hsv_frame, lower_violet, upper_violet)
    # cv2.imshow("Mask", mask)
    # Noise removal (reduced iterations for better performance)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((3,3), np.uint8), iterations=2)
    mask = cv2.dilate(mask, np.ones((3,3), np.uint8), iterations=1)

    # Extract cloak area (background)
    part1 = cv2.bitwise_and(background_resized, background_resized, mask=mask)

    # Non-red area
    red_free = cv2.bitwise_not(mask)
    part2 = cv2.bitwise_and(current_frame, current_frame, mask=red_free)

    # Final output
    final_output = part1 + part2

    cv2.imshow("Invisibility Cloak", final_output)

    # Exit key (fixed)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()