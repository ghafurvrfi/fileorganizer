import os
import shutil

def main():
    # Define categories and their extensions
    categories = {
        'Images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.jfif'],
        'Documents': ['.pdf', '.docx', '.txt', '.doc'],
        'Videos': ['.mp4', '.avi', '.mkv', '.mov'],
        'Audio': ['.mp3', '.wav', '.flac', '.m4a'],
        'Archives': ['.zip', '.rar', '.7z', '.tar.gz'],
        'Misc': []  # For uncategorized files
    }
    
    # Prompt for directory path
    path = input("Enter the directory path to organize: ").strip()
    if not os.path.isdir(path):
        print("Error: Invalid directory path.")
        return
    
    # Get top-level files only
    files = [f for f in os.listdir(path) if os.path.isfile(os.path.join(path, f))]
    if not files:
        print("No files found in the directory.")
        return
    
    # Categorize files
    categorized = {cat: [] for cat in categories}
    for file in files:
        ext = os.path.splitext(file)[1].lower()
        found = False
        for cat, exts in categories.items():
            if cat != 'Misc' and ext in exts:
                categorized[cat].append(file)
                found = True
                break
        if not found:
            categorized['Misc'].append(file)
    
    # Display summary
    print("\nFiles to move:")
    for cat, flist in categorized.items():
        if flist:
            print(f"{cat}: {', '.join(flist)}")
    
    # Confirmation
    confirm = input("\nProceed with moving files? (y/n): ").strip().lower()
    if confirm != 'y':
        print("Operation cancelled.")
        return
    
    # Move files
    moved_count = 0
    for cat, flist in categorized.items():
        if not flist:
            continue
        subdir = os.path.join(path, cat)
        try:
            os.makedirs(subdir, exist_ok=True)
        except OSError as e:
            print(f"Error creating {cat} folder: {e}")
            continue
        
        for file in flist:
            src = os.path.join(path, file)
            dst = os.path.join(subdir, file)
            try:
                shutil.move(src, dst)
                moved_count += 1
            except (shutil.Error, PermissionError, OSError) as e:
                print(f"Error moving {file}: {e}")
    
    print(f"\nOperation complete. Moved {moved_count} files.")

if __name__ == "__main__":
    main()