# Import libraries
import cv2
import numpy as np
# Load input image
img = cv2.imread(r"C:\Users\reddy\OneDrive\Desktop\COMPUTER VISION\WATCH.png")
h, w = img.shape[:2]
# Load Pre-trained MobileNet SSD Model
net = cv2.dnn.readNetFromCaffe(
    "MobileNetSSD_deploy.prototxt",
    "MobileNetSSD_deploy.caffemodel"
)
# Class labels
classes = ["background","aeroplane","bicycle","bird","boat","bottle",
           "bus","car","cat","chair","cow","diningtable","dog","horse",
           "motorbike","person","pottedplant","sheep","sofa","train",
           "tvmonitor","watch"]
# Convert image into blob
blob = cv2.dnn.blobFromImage(img, 0.007843, (300,300), 127.5)
# Give input to network
net.setInput(blob)
detections = net.forward()
# Detect objects
for i in range(detections.shape[2]):
    confidence = detections[0,0,i,2]
    if confidence > 0.5:
        idx = int(detections[0,0,i,1])
        label = classes[idx]
        box = detections[0,0,i,3:7] * np.array([w,h,w,h])
        (x1, y1, x2, y2) = box.astype("int")
        # Draw rectangle and label
        cv2.rectangle(img, (x1,y1), (x2,y2), (0,255,0), 2)
        cv2.putText(img, label, (x1,y1-10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)
# Show output
cv2.imshow("Detected Watch", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
