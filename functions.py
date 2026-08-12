from ultralytics import YOLO

model = YOLO("best.pt")

def guns(image_path):
    results = model.predict(source=image_path, save=True,)
    return results