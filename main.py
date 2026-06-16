import os
import shutil

#folder path you want to organize
folder_path = "C:\\Users\\PRATIK\\Desktop\\Python codes\\File Organizer\\"
#dictionary to hold file extensions and their corresponding folder names
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx", ".pptx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Music": [".mp3", ".wav", ".xml"],
    "Archives": [".zip", ".rar", ".tar", ".gz"]
}
#function to organize files
def organize_files():
    for filename in os.listdir(folder_path):
        file_extension = os.path.splitext(filename)[1].lower()
        for folder_name, extensions in file_types.items():
            if file_extension in extensions:
                destination_folder = os.path.join(folder_path, folder_name)
                if not os.path.exists(destination_folder):
                    os.makedirs(destination_folder)
                shutil.move(os.path.join(folder_path, filename), os.path.join(destination_folder, filename))
                break


if __name__ == "__main__":
    organize_files()
    print("Files have been organized successfully!")