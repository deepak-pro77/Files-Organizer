# Imports
# --------------------------------------------------------------
import os
import shutil
from pathlib import Path

# Global Variables
# ------------------------------------------------------
PATH_DOWNLOADS = r"G:\Downloads"  # Dev/local
# PATH_DOWNLOADS = Path.home() / "Downloads"  # Universal


# Define Sorting Rules
# --------------------------------------------------------
CATEGORIES = {
    "_Images": [".jpg", ".jpeg", ".png"],
    "_GIF": [".gif"],
    "_Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "_Audios": [".mp3", ".wav"],
    "_Docs": [".pdf", ".docx", ".txt"],
    "_ZIPs": [".zip", ".rar", ".7z"],
    "_Installers": [".exe", ".mvi"],
    "_Code": [".py", ".html", ".js", ".css", ".md"],
    "_Data": [".xlsx", ".csv"],
    "_Design": [".fgg", ".psd", ".svg"],
    "_Subtitles": [".vtt"]
}

# Functions
# --------------------------------------------------------------


def get_file_cat(filename):

    # Ignore Sorting Folders
    if filename.startswith("_"):
        return None

    # 📂 Folder
    filepath = os.path.join(PATH_DOWNLOADS, filename)
    if os.path.isdir(filepath):
        return "_Folders"

    # 📄 File
    else:
        file_extension = "." + filename.split(".")[-1]
        for cat, list_keywords in CATEGORIES.items():
            if file_extension.lower() in list_keywords:
                return cat

        print(
            f"❓ {file_extension} - Not Supported. File: ({filename}) (placed in _Others)")
        return "_Others"


# Read all files
# ------------------------------------------------------------
def sort_downloads():

    # Placeholders
    count, fails = 0, 0
    failed_msgs = []

    all_files = os.listdir(PATH_DOWNLOADS)
    folders = [f for f in all_files if os.path.isdir(
        os.path.join(PATH_DOWNLOADS, f)) and not f.startswith("_")]
    files = [f for f in all_files if not os.path.isdir(
        os.path.join(PATH_DOWNLOADS, f))]

    # Report to Console
    print("-" * 40)
    print("Scanning Downloads folder....")
    print(f'📂 Folders Found : {len(folders)}')

    if files:
        print(f"📄 Files Found : {len(files)}")
        print("\n-----------------Sorting-------------------")
    else:
        print("📄 Files Found : 0")
        print("\nNothing to Sort here....")

    for file in all_files:

        # Get File Category (based on rules)
        dir_name = get_file_cat(file)

        if dir_name:

            # Create Sorting Folders
            dir_filepath = os.path.join(PATH_DOWNLOADS, dir_name)
            if not os.path.exists(dir_filepath):
                os.makedirs(dir_filepath)

            # Define Old/New paths
            old_path = os.path.join(PATH_DOWNLOADS, file)
            new_path = os.path.join(PATH_DOWNLOADS, dir_name, file)

            # Move Files
            try:
                shutil.move(old_path, new_path)
                print(f"🔜 {dir_name}/{file}")
                count += 1

            except Exception as e:
                failed_msgs.append(f"❌ {dir_name}/{file} - {e}")
                fails += 1

    if count:
        print(f"\nSuccessfully Sorted {count} files.")

    if fails:
        print("-"*40)
        print(f'❌ Failed to sort {fails} files.')
        for msg in failed_msgs:
            print(msg)


# Main
if __name__ == "__main__":
    sort_downloads()
