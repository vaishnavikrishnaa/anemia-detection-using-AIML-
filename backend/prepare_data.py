import os
import pandas as pd
import shutil
import random

# Paths
base_path = "data/dataset anemia/Italy"
excel_path = os.path.join(base_path, "Italy.xlsx")

train_path = "data/train"
val_path = "data/val"

# Create folders
for split in ["train", "val"]:
    for cls in ["anemic", "normal"]:
        folder_path = f"data/{split}/{cls}"
        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

# Load Excel
df = pd.read_excel(excel_path)

# Create label mapping
# Create label mapping
label_map = {}
for _, row in df.iterrows():
    patient_id = str(row["Number"])

    try:
        hgb = float(row["Hgb"])
    except:
        continue

    if hgb < 12:
        label_map[patient_id] = "anemic"
    else:
        label_map[patient_id] = "normal"

# Split ratio
split_ratio = 0.8

# Process folders
for patient_id in os.listdir(base_path):
    patient_path = os.path.join(base_path, patient_id)

    if not os.path.isdir(patient_path):
        continue

    label = label_map.get(patient_id)
    if label is None:
        continue

    # Choose train or val
    split = "train" if random.random() < split_ratio else "val"

    for file in os.listdir(patient_path):
        src = os.path.join(patient_path, file)

        if file.endswith((".jpg", ".png")):
            dst = os.path.join(f"data/{split}/{label}", file)

            shutil.copy(src, dst)

print("✅ Dataset prepared successfully!")