import cv2

# Read image
img = cv2.imread("road.webp")

# Rotate 90 degrees clockwise
rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Save rotated image
cv2.imwrite("rotated_image.jpg", rotated)

print("Rotated image saved successfully.")