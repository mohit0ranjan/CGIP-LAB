import cv2 
import os 

# 1. Read image 
img = cv2.imread("input.jpg") 

# Check if image is loaded 
if img is None: 
    print("Error: Image not found") 
    exit() 

# 2. Get image properties 
height, width = img.shape[:2] 

# Channels (1 for grayscale, 3 for color) 
if len(img.shape) == 2: 
    channels = 1 
else: 
    channels = img.shape[2] 

# 3. Print details 
print("Width:", width) 
print("Height:", height) 
print("Channels:", channels) 

# 4. Display image 
cv2.imshow("Image Window", img) 
cv2.waitKey(0) 
cv2.destroyAllWindows() 

# 5. Save copy 
os.makedirs("outputs", exist_ok=True) 
cv2.imwrite("outputs/copy.png", img) 
print("Image saved as outputs/copy.png")