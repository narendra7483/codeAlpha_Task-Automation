import os
import shutil
from datetime import datetime

def move_jpg_files(source_folder, destination_folder, log_file="log.txt"):
    # Validate source folder exists
    if not os.path.isdir(source_folder):
        raise FileNotFoundError(f"Source folder does not exist: {source_folder}\nUse full path like: /Users/narendra/Desktop/test_src")
    
    # Create destination folder if not exists
    if not os.path.exists(destination_folder):
        os.makedirs(destination_folder)

    # Open log file in append mode
    with open(log_file, "a") as log:
        # List all files in source folder
        for filename in os.listdir(source_folder):
            if filename.lower().endswith(".jpg"):
                source_path = os.path.join(source_folder, filename)
                destination_path = os.path.join(destination_folder, filename)

                # Move file
                shutil.move(source_path, destination_path)

                # Log entry
                log.write(f"{datetime.now()} - Moved: {filename}\n")

                print(f"Moved: {filename}")

    print("\n✔ All JPG files moved successfully!")
    print(f"✔ Log updated at: {log_file}")


if __name__ == "__main__":
    print("=== JPG File Organizer ===")

    source = input("Enter source folder path (full path, e.g., /Users/narendra/Desktop/test_src): ").strip()
    destination = input("Enter destination folder path (full path, e.g., /Users/narendra/Desktop/test_dest): ").strip()

    move_jpg_files(source, destination)
