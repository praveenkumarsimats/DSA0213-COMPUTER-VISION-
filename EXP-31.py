import cv2
import numpy as np

# Step 1: Read image
img = cv2.imread(r"C:\Users\reddy\OneDrive\Desktop\COMPUTER VISION\iii.jpg")

if img is None:
    print("Image not found")
    exit()

# Step 2: Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 3: Create kernel
kernel = np.ones((5,5), np.uint8)

# Step 4: Apply Black Hat operation
blackhat = cv2.morphologyEx(gray, cv2.MORPH_BLACKHAT, kernel)

# Step 5: Display images
cv2.imshow("Original Image", gray)
cv2.imshow("Black Hat Result", blackhat)

cv2.waitKey(0)
cv2.destroyAllWindows()
