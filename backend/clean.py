from PIL import Image
import os

def clean_folder(folder):
    for root, _, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)
            try:
                img = Image.open(path)
                img.verify()
            except:
                print("Removing:", path)
                os.remove(path)

clean_folder("data/train")
clean_folder("data/val")

print("✅ Cleaned dataset")