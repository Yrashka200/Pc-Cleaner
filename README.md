#  PC Cleaner

A powerful, user-friendly Python tool for cleaning and optimizing your Windows PC. Quickly remove temporary files, analyze system performance, and keep your computer running smoothly!

##  Features

- **Quick Clean**: Automatically remove temporary files from multiple locations to free up disk space
- **System Analysis**: Get detailed insights into disk usage, RAM consumption, and temporary file sizes
- **Recycle Bin Emptying**: Safely empty the recycle bin (requires `winshell` library)
- **Cross-Platform**: Built for Windows (extendable to other OS with modifications)
- **Simple CLI**: Easy-to-use menu-driven interface

##  Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/pc-cleaner.git
   cd pc-cleaner
   ```

2. **Install dependencies**:
   ```bash
   pip install psutil winshell
   ```

3. **Run the application**:
   ```bash
   python files/main.py
   ```

##  Usage

Upon running, you'll see a simple menu:

- **1. 🔍 System Analysis**: Perform a quick system analysis
- **2. 🗑️ Quick Clean**: Clean temporary files
- **5. ❌ Exit**: Exit the application

Select your action and press Enter to continue.

##  Project Structure

```
pc-cleaner/
├── files/
│   ├── main.py          # Main entry point
│   ├── cleaner.py       # Cleaning functionalities
│   └── others/
│       ├── utils.py     # Utility functions
│       └── analyzer.py  # System analysis tools
└── README.md           # This file
```


## 📝 Requirements

- Python 3.6+
- Windows OS (for full functionality)
- Required packages: `psutil`, `winshell`



