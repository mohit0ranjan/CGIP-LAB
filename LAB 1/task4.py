import cv2 
import os 
import numpy as np 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 

# ---------------- A) BRIGHTNESS ---------------- 
# Increase brightness 
bright_plus = cv2.add(img, np.ones(img.shape, dtype="uint8") * 50) 
# Decrease brightness 
bright_minus = cv2.subtract(img, np.ones(img.shape, dtype="uint8") * 50) 
# Save brightness outputs 
cv2.imwrite("outputs/bright_plus.png", bright_plus) 
cv2.imwrite("outputs/bright_minus.png", bright_minus) 

# ---------------- B) CONTRAST ---------------- 
# Increase contrast (alpha > 1) 
alpha = 1.5   # contrast control 
beta = 0      # brightness control 
contrast_high = cv2.convertScaleAbs(img, alpha=alpha, beta=beta) 
# Save contrast output 
cv2.imwrite("outputs/contrast_high.png", contrast_high) 

# ---------------- C) NEGATIVE ---------------- 
# Image negative (inversion) 
negative = 255 - img 
# Save negative image 
cv2.imwrite("outputs/negative.png", negative) 

# Display all results 
cv2.imshow("Original", img) 
cv2.imshow("Brightness +", bright_plus) 
cv2.imshow("Brightness -", bright_minus) 
cv2.imshow("High Contrast", contrast_high) 
cv2.imshow("Negative", negative) 
cv2.waitKey(0) 
cv2.destroyAllWindows()