import cv2 
import os 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 

# ---------------- Averaging Blur ---------------- 
blur_avg = cv2.blur(img, (5, 5)) 
cv2.imwrite("outputs/blur_avg.png", blur_avg) 

# ---------------- Gaussian Blur ---------------- 
blur_gaussian = cv2.GaussianBlur(img, (5, 5), 0) 
cv2.imwrite("outputs/blur_gaussian.png", blur_gaussian) 

# ---------------- Median Blur ---------------- 
blur_median = cv2.medianBlur(img, 5) 
cv2.imwrite("outputs/blur_median.png", blur_median) 

# ---------------- Bilateral Filter (Optional) ---------------- 
blur_bilateral = cv2.bilateralFilter(img, 9, 75, 75) 
cv2.imwrite("outputs/blur_bilateral.png", blur_bilateral) 

# Display results 
cv2.imshow("Original", img) 
cv2.imshow("Averaging Blur", blur_avg) 
cv2.imshow("Gaussian Blur", blur_gaussian) 
cv2.imshow("Median Blur", blur_median) 
cv2.imshow("Bilateral Filter", blur_bilateral) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 