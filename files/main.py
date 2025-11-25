import os
import sys
from cleaner import Cleaner
from others.analyzer import Analyzer
from others.utils import clear_screen, print_colored

def main():
    cleaner = Cleaner()
    analyzer = Analyzer()

    while True:
        clear_screen()
        print_colored("🚀 PC Cleaner & Optimizer", "cyan")
        print("=" * 40)

        print_colored("1. 🔍 System Analysis")
        print_colored("2. 🗑️  Quick Clean")
        print_colored("3. ❌ Exit")

        choice = input("\nChoose an action: ").strip()

        if choice == "1":
            analyzer.quick_analysis()
        elif choice == "2":
            cleaner.quick_clean()
        elif choice == "3":
            print_colored("Goodbye! 👋")
            break
        else:
            print_colored("Invalid choice!")

        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
