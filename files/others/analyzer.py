import os
import psutil
from pathlib import Path
from .utils import format_size, print_colored, get_folder_size

class Analyzer:
    def quick_analysis(self):
        print_colored("📊 System analysis...", "cyan")

        # Disk space
        disk = psutil.disk_usage('/')
        print_colored(f"💾 Total space: {format_size(disk.total)}", "white")
        print_colored(f"💾 Free space: {format_size(disk.free)}", "green")
        print_colored(f"💾 Used space: {format_size(disk.used)}", "yellow")

        # Memory
        memory = psutil.virtual_memory()
        print_colored(f"🧠 RAM usage: {memory.percent}%",
                     "green" if memory.percent < 70 else "red")

        # Temporary files
        temp_size = get_folder_size(Path(os.environ['TEMP']))
        print_colored(f"🗑️  Temporary files: {format_size(temp_size)}", "yellow")
    
    def detailed_analysis(self):
        print_colored("🔍 Detailed analysis...", "cyan")

        # Analysis of large folders
        user_profile = Path.home()
        large_folders = self.find_large_folders(user_profile, limit=10)

        print_colored("\n📁 Largest folders:", "yellow")
        for folder, size in large_folders:
            print_colored(f"  {format_size(size):>10} - {folder}", "white")
    
    def find_large_folders(self, path, limit=10):
        folders = []
        try:
            for item in path.iterdir():
                if item.is_dir():
                    try:
                        size = get_folder_size(item)
                        folders.append((str(item), size))
                    except (PermissionError, OSError):
                        continue
        except Exception:
            pass
        
        return sorted(folders, key=lambda x: x[1], reverse=True)[:limit]
