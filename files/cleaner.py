import os
import shutil
import tempfile
from pathlib import Path
from others.utils import format_size, print_colored, confirm_action

class Cleaner:
    def __init__(self):
        self.temp_folders = [
            tempfile.gettempdir(),
            os.path.expanduser("~\\AppData\\Local\\Temp"),
            "C:\\Windows\\Temp",
            os.path.expanduser("~\\AppData\\Local\\Microsoft\\Windows\\INetCache")
        ]
    
    def quick_clean(self):
        print_colored("🔍 Searching for temporary files...")
        total_freed = 0

        for folder in self.temp_folders:
            if os.path.exists(folder):
                freed = self.clean_folder(folder)
                total_freed += freed

        print_colored(f"✅ Freed: {format_size(total_freed)}")
    
    def clean_folder(self, folder_path):
        total_size = 0
        try:
            for item in Path(folder_path).rglob('*'):
                if item.is_file():
                    try:
                        file_size = item.stat().st_size
                        item.unlink()
                        total_size += file_size
                        print_colored(f"🗑️  Deleted: {item.name}")
                    except (PermissionError, OSError):
                        continue
        except Exception as e:
            print_colored(f"⚠️  Error cleaning {folder_path}: {e}")
        
        return total_size
    
    def clean_recycle_bin(self):
        print_colored("🗑️  Cleaning recycle bin...")
        try:
            import winshell
            winshell.recycle_bin().empty(confirm=False)
            print_colored("✅ Recycle bin cleaned")
        except ImportError:
            print_colored("⚠️  Install winshell to clean recycle bin")
