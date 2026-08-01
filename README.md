# Study Scheduler

A cross-platform Python tool to split video courses or playlists into daily study schedules.  
Exports both `.ics` calendar files and `.xspf` playlists for each day.

---

## 🚀 Features
- Parse `.xspf` playlists or video chapters (`.mp4`, `.mkv`)
- Build daily study schedules based on time limits
- Export to `.ics` (calendar) and `.xspf` (playlists)
- Works on **Windows** and **Linux**

---

## 📦 Installation

### 1. Install Python
Ensure Python 3.8+ is installed:
- Windows: [Download Python](https://www.python.org/downloads/windows/)
- Linux: usually preinstalled (`python3 --version`)

### 2. Install ffmpeg
- Windows: [Download ffmpeg](https://ffmpeg.org/download.html) and add it to PATH
- Linux: `sudo apt install ffmpeg` (Debian/Ubuntu) or `sudo dnf install ffmpeg` (Fedora)

### 3. Clone or download this project
```bash
git clone https://github.com/yourusername/study-scheduler.git
cd study-scheduler
