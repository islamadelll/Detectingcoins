# Coin Detection Using YOLOv8

## **1. Project Overview**

This project detects **coins** in images and videos using **YOLOv8**, a powerful object detection model. The model was trained on a custom dataset that I uploaded and labeled on **Roboflow**.

The project includes:

* Training code (modelcreation.ipynb)
* Inference script (detecting.py)
* Trained model (model.pt)
* Example detection results (runs/detect/)
* Images and video for testing

---

## **2. Dataset**

I collected and uploaded my own dataset, then labeled it using **Roboflow**. After finishing the labeling process, Roboflow generated a YOLOv8-compatible dataset that I used for training.

Dataset includes:

* Images of coins
* Proper annotations for each coin

---

## **3. Training the Model**

The model was trained using the notebook: **modelcreation.ipynb**.

Training steps included:

1. Importing YOLOv8 from Ultralytics
2. Loading the custom Roboflow dataset
3. Training the model for several epochs
4. Exporting the final model as **model.pt**

The trained model is saved in the repository.

---

## **4. Running Detection**

To run detection on images or video, use the script **detecting.py**.

### **Example:**

```bash
python detecting.py
```

This script:

* Loads model.pt
* Reads the input image or video
* Runs YOLOv8 inference
* Saves results into the folder: **runs/detect/**

---

## **5. Results**

All detection results and screenshots are located in:

```
runs/detect/
```

These include:

* Images with bounding boxes around detected coins
* Confidence scores
* Example outputs after running the model

---

## **6. Files Included in This Repository**

```
├── coins1.jpeg
├── coins2.jpeg
├── coins4.jpeg
├── coinsvid.mp4
├── detecting.py
├── model.pt
├── modelcreation.ipynb
└── runs/detect/  (contains detection screenshots)
```

---

## **7. Requirements**

Install required libraries:

```bash
pip install ultralytics opencv-python numpy
```

---

