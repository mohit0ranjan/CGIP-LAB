import cv2 
import os 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Convert to grayscale 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

# Display grayscale image 
cv2.imshow("Grayscale Image", gray) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 

# Save grayscale image 
os.makedirs("outputs", exist_ok=True) 
cv2.imwrite("outputs/gray.png", gray) 

# Print grayscale image shape 
print("Grayscale image shape (H, W):", gray.shape) 

# Print value of one sample pixel 
print("Pixel value at [50,50]:", gray[50, 50])