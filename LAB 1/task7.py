import cv2 
import os 

# Read input image 
img = cv2.imread("input.jpg") 
if img is None: 
    print("Error: Image not found") 
    exit() 

# Convert to grayscale 
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

# Apply Gaussian blur (recommended before Canny) 
blur = cv2.GaussianBlur(gray, (5, 5), 0) 

# Apply Canny Edge Detection 
edges = cv2.Canny(blur, 100, 200) 

# Create outputs folder 
os.makedirs("outputs", exist_ok=True) 

# Save edge image 
cv2.imwrite("outputs/edges.png", edges) 

# Display images 
cv2.imshow("Original Image", img) 
cv2.imshow("Edges (Canny)", edges) 
cv2.waitKey(0) 
cv2.destroyAllWindows()