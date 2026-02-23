import os
import shutil

# --- CONFIGURATION ---
# Define which extensions go to which folders
EXTENSIONS_MAP = {
    '.jpg': 'Images', '.jpeg': 'Images', '.png': 'Images', '.gif': 'Images',
    '.pdf': 'Documents', '.docx': 'Documents', '.txt': 'Documents', '.pptx': 'Documents',
    '.xlsx': 'Spreadsheets', '.csv': 'Spreadsheets',
    '.mp4': 'Videos', '.mov': 'Videos',
    '.zip': 'Archives', '.tar': 'Archives'
}

def organize_folder(target_path):
    # track results for the final report
    count = 0
    moved_types = set()

    # 1. Validation: Ensure the path exists
    if not os.path.exists(target_path):
        print(f"Error: Path '{target_path}' does not exist.")
        return

    # 2. Iterate through every item in the folder
    for filename in os.listdir(target_path):
        filepath = os.path.join(target_path, filename)

        # 3. Skip directories (we only want to move files)
        if os.path.isdir(filepath):
            continue

        # 4. Extract extension and handle casing
        name, ext = os.path.splitext(filename)
        ext = ext.lower()

        # 5. Determine Destination Folder (Logic: Map vs. Others)
        if ext in EXTENSIONS_MAP:
            dest_folder_name = EXTENSIONS_MAP[ext]
        else:
            dest_folder_name = "OTHERS"

        # 6. Create the destination path
        dest_dir = os.path.join(target_path, dest_folder_name)

        # 7. Create folder if it's missing
        if not os.path.exists(dest_dir):
            os.makedirs(dest_dir)

        # 8. Move the file (Safety Check: Don't overwrite if file exists)
        final_destination = os.path.join(dest_dir, filename)
        if os.path.exists(final_destination):
            print(f"Skipped: {filename} already exists in {dest_folder_name}")
            continue

        shutil.move(filepath, final_destination)
        
        # Update metrics
        count += 1
        moved_types.add(dest_folder_name)

    # 9. Final Summary Report
    print("-" * 30)
    print(f"ORGANIZATION COMPLETE")
    print(f"Files Moved: {count}")
    print(f"Categories Created: {list(moved_types)}")
    print("-" * 30)

# Run the program
if __name__ == "__main__":
    target = input("Enter the full path of the folder to organize: ")
    organize_folder(target)