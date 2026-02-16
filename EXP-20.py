import cv2
import numpy as np

# Step 1: Read image
img = cv2.imread(r"C:\Users\reddy\OneDrive\Desktop\COMPUTER VISION\iii.jpg")
# Step 2: Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 3: Apply Gaussian Blur
blur = cv2.GaussianBlur(gray, (5, 5), 0)

# Step 4: Choose A value (A ≥ 1)
A = 2   # Try 1.5, 2, 3 etc.

# Step 5: Apply High-Boost formula
highboost = cv2.addWeighted(gray, A, blur, -1, 0)

# Display images
cv2.imshow("Original Image", gray)
cv2.imshow("Blurred Image", blur)
cv2.imshow("High-Boost Image", highboost)

cv2.waitKey(0)
cv2.destroyAllWindows()
