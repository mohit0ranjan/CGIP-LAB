import cv2 
import os 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Convert to grayscale 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

# Apply simple threshold 
# threshold value = 127 
_, thresh = cv2.threshold(gray, 127, 255, cv2.THRESH_BINARY) 

# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 

# Save thresholded image 
cv2.imwrite("outputs/thresh_simple.png", thresh) 

# Display images 
cv2.imshow("Grayscale Image", gray) 
cv2.imshow("Thresholded Image", thresh) 
cv2.waitKey(0) 
cv2.destroyAllWindows()