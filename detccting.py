
from ultralytics import YOLO

model = YOLO(r"model.pt") 

"""video_path = r"coinsvid.mp4"

# Run detection on the video
results = model.predict(
    source=video_path,  # path to video
    show=True,          # display while running
    save=True,          # save the output video
    conf=0.5,           # confidence threshold
)"""
"""img_path = r"coins2.jpeg"

results = model.predict(
    source=img_path,  # path to video
    show=True,          # display while running
    save=True,          # save the output video       
)"""

