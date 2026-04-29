# import cv2 - open cv for image processing

import cv2

# video capturing object
cap = cv2.VideoCapture(0) #this is my webcam

# get the background image
while cap.isOpened():
    ret, background = cap.read() #reading from the webcam
    if ret:
        cv2.imshow("image", background)
        if cv2.waitKey(5) == ord('q'):
            # save the background image
            cv2.imwrite("image.jpg", background)
            break
cap.release()
cv2.destroyAllWindows()