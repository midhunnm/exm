from ultralytics import YOLO

model = YOLO("yolov8n.pt")

results = model("road.jpg")

count = sum(
    model.names[int(box.cls[0])] in ["car", "bus", "truck", "motorcycle"]
    for box in results[0].boxes
)

print("Vehicles:", count)