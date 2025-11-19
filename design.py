import time
from PIL import Image, ExifTags
import os, pillow_heif
from datetime import datetime
pillow_heif.register_heif_opener()

# img_path = r"C:\Users\ZEUS\Desktop\dumy folder\18-04-2025_004.jpg" #python --version
def get_datetaken(img_path):
    """Extracts the date the photo was taken from image metadata."""
    try:
        with Image.open(img_path) as img:
            date_str = None
            if img_path.lower().endswith('.heic'):
                print("executing heic")
                exif_data = img.getexif()
                print(exif_data)
                if exif_data:
                    date_str = exif_data.get(306)
            if img_path.lower().endswith(('.jpg', '.jpeg')):
                print(f"executing jpg----{img_path}")
                exif_data = img._getexif()
                print(exif_data)
                if exif_data:
                    date_str = exif_data.get(36867)
            if date_str:
                return datetime.strptime(date_str, '%Y:%m:%d %H:%M:%S')
            if date_str is None:
                timestamp = os.path.getmtime(img_path)
                return datetime.fromtimestamp(timestamp)
    except Exception:
        print("executing exception")
        timestamp = os.path.getmtime(img_path)
        return datetime.fromtimestamp(timestamp)
# date = get_datetaken(img_path=img_path)
# print(date)

def rename_photos(folder_path):
    """Renames all image files in *folder_path* based on the date they were taken
    and moves each file into a sub-folder named after the month it was taken
    (format: MM-YYYY)."""
    file_counter = {}
    for filename in os.listdir(folder_path):
        if filename.lower().endswith(('.jpg', '.jpeg', '.heic', '.png')):
            # ---- 1. get date taken ------------------------------------------------
            old_path = os.path.join(folder_path, filename)
            time_taken = get_datetaken(old_path)
            date_taken = time_taken.strftime('%d-%m-%Y') # e.g., "15-11-2025"
            month_key = time_taken.strftime("%B,%Y") # November,2025

            # ---- 2. build destination folder --------------------------------------
            month_folder_path = os.path.join(folder_path,month_key)
            os.makedirs(month_folder_path, exist_ok=True)

            # Handle multiple photos on the same day with a counter
            if date_taken not in file_counter:
                file_counter[date_taken] = 1
            else:
                file_counter[date_taken] += 1
            
            counter_str = str(file_counter[date_taken]).zfill(3) # e.g., "001", "002"
            _, extension = os.path.splitext(filename) # ('image', '.jpg')
            new_name = f"{date_taken}_{counter_str}{extension}"
            new_path = os.path.join(month_folder_path, new_name)

            # Checking if same file exists already or not
            if not os.path.exists(new_path):
                print(f"Renaming '{filename}' to '{new_name}'")
                os.rename(old_path, new_path)
            else:
                print(f"Skipping '{filename}', a file named '{new_name}' already exists.")

folder_path = r"C:\Users\ZEUS\Desktop\dumy folder"

rename_photos(folder_path)

