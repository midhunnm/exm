import cv2

# Open webcam
cap = cv2.VideoCapture(0)

# Get frame size
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# Video writer
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('recorded_video.mp4', fourcc, 20.0, (width, height))

print("Recording... Press 'q' to stop.")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    # Save frame to video
    out.write(frame)

    # Show live video
    cv2.imshow("Recording", frame)

    # Stop recording when q is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out.release()
cv2.destroyAllWindows()

print("Video saved as recorded_video.mp4")