import os
import shutil

# Source folder (where files currently are)
source_folder = "Screenshots"

# Destination folder (where jpg files will go)
destination_folder = "Images"

# Create destination folder if it doesn't exist
os.makedirs(destination_folder, exist_ok=True)

# Loop through all files in source folder
for file in os.listdir(source_folder):

    # Check if file ends with .jpg
    if file.endswith(".jpg"):

        # Full path of source file
        source_path = os.path.join(source_folder, file)

        # Full path of destination file
        destination_path = os.path.join(destination_folder, file)

        # Move the file
        shutil.move(source_path, destination_path)

        print(f"{file} moved successfully!")

print("All JPG files moved.")