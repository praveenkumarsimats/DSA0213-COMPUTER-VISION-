import cv2
import numpy as np
# Read image
img = cv2.imread(r"C:\Users\reddy\OneDrive\Desktop\COMPUTER VISION\iii.jpg")
h, w = img.shape[:2]
# Source points
src = np.array([
    [50, 50],
    [300, 50],
    [50, 300],
    [300, 300]
], dtype=float)
# Destination points
dst = np.array([
    [0, 0],
    [w, 0],
    [0, h],
    [w, h]
], dtype=float)
# Construct matrix A for DLT
A = []
for i in range(4):
    x, y = src[i][0], src[i][1]
    u, v = dst[i][0], dst[i][1]
    A.append([-x, -y, -1, 0, 0, 0, x*u, y*u, u])
    A.append([0, 0, 0, -x, -y, -1, x*v, y*v, v])
A = np.array(A)
# Solve using SVD
U, S, Vt = np.linalg.svd(A)
# Last row of V (transpose) gives solution
H = Vt[-1].reshape(3, 3)
# Apply transformation
dlt_img = cv2.warpPerspective(img, H, (w, h))
# Display images
cv2.imshow("Original Image", img)
cv2.imshow("DLT Transformed Image", dlt_img)

cv2.waitKey(0)
cv2.destroyAllWindows()
