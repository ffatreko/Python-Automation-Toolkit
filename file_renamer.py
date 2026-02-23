import os
from datetime import datetime

# --- CONFIGURATION ---
TARGET_DIRECTORY = "./my_photos"  # Change this to your folder path
PREFIX = "Project_Alpha"
DRY_RUN = True  # Keep TRUE until you verify the output in the console
EXTENSIONS_TO_RENAME = ['.jpg', '.jpeg', '.png', '.pdf'] # Only rename these types

def bulk_rename(folder_path, prefix):
    """
    Renames files in a directory with a prefix, date, and counter.
    """
    # 1. Validation
    if not os.path.exists(folder_path):
        print(f"Error: The directory '{folder_path}' does not exist.")
        return

    # 2. Get list of files
    files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]
    print(f"Found {len(files)} files. Starting process (Dry Run: {DRY_RUN})...\n")

    count = 0
    for filename in files:
        old_path = os.path.join(folder_path, filename)
        name, ext = os.path.splitext(filename)

        # 3. Filter by extension
        if ext.lower() not in EXTENSIONS_TO_RENAME:
            continue

        # 4. Get File Date (Last Modified)
        mtime = os.path.getmtime(old_path)
        date_str = datetime.fromtimestamp(mtime).strftime('%Y-%m-%d')

        # 5. Construct New Name: Prefix_Date_Counter.extension
        new_name = f"{prefix}_{date_str}_{count:03d}{ext.lower()}"
        new_path = os.path.join(folder_path, new_name)

        # 6. Execution / Simulation
        if DRY_RUN:
            print(f"[PREVIEW] {filename}  --->  {new_name}")
        else:
            try:
                os.rename(old_path, new_path)
                print(f"[SUCCESS] {filename}  --->  {new_name}")
            except Exception as e:
                print(f"[ERROR] Could not rename {filename}: {e}")
        
        count += 1

    print(f"\nFinished. Processed {count} files.")
    if DRY_RUN:
        print("!!! Reminder: This was a DRY RUN. Change DRY_RUN to False to apply changes. !!!")

if __name__ == "__main__":
    bulk_rename(TARGET_DIRECTORY, PREFIX)