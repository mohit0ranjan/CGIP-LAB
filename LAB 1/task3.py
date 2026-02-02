import cv2 
import os 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 

# ---------------- A) RESIZE ---------------- 
# Resize to 50% 
height, width = img.shape[:2] 
resize_half = cv2.resize(img, (width // 2, height // 2)) 

# Save resized image 
cv2.imwrite("outputs/resize_half.png", resize_half) 

# ---------------- B) CROP ---------------- 
# Crop 200x200 region from center 
center_y = height // 2 
center_x = width // 2 
crop = img[
    center_y - 100 : center_y + 100, 
    center_x - 100 : center_x + 100 
] 

# Save cropped image 
cv2.imwrite("outputs/crop.png", crop) 

# Display results 
cv2.imshow("Original Image", img) 
cv2.imshow("Resized (50%)", resize_half) 
cv2.imshow("Cropped (200x200)", crop) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 