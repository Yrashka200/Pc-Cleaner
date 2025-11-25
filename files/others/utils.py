import os
import shutil
from pathlib import Path


def format_size(size_bytes):
    if size_bytes == 0:
        return "0 B"
    units = ['B', 'KB', 'MB', 'GB']
    for unit in units:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} TB"

def get_folder_size(path):
    total = 0
    try:
        for entry in Path(path).rglob('*'):
            if entry.is_file():
                total += entry.stat().st_size
    except (PermissionError, OSError):
        pass
    return total

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def confirm_action(message):
    response = input(f"{message} (y/N): ").strip().lower()
    return response in ['y', 'yes']

def print_colored(message, color=None):
    print(message)
