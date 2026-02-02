import cv2 
import os 
# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 
# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 
# ---------------- Pipeline ---------------- 
# 1. Convert to grayscale 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
# 2. Apply Gaussian Blur 
blur = cv2.GaussianBlur(gray, (5, 5), 0) 
# 3. Apply threshold 
_, thresh = cv2.threshold(blur, 127, 255, cv2.THRESH_BINARY) 
# Save binary image used for contours 
cv2.imwrite("outputs/binary_for_contours.png", thresh) 
# 4. Find contours 
contours, _ = cv2.findContours( 
    thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE 
) 
# 5. Draw contours on a copy of original image 
contour_img = img.copy() 
cv2.drawContours(contour_img, contours, -1, (0, 255, 0), 2) 
# Save final contour image 
cv2.imwrite("outputs/contours.png", contour_img) 
# Print number of contours 
print("Number of contours found:", len(contours)) 
# Display results 
cv2.imshow("Binary Image", thresh) 
cv2.imshow("Contours", contour_img) 
cv2.waitKey(0) 
cv2.destroyAllWindows()