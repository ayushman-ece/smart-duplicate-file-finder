# 🗂️ Smart Duplicate File Finder

## 📌 Project Overview
A Python command-line tool that scans folders and detects duplicate files using SHA-256 hashing, helping users identify unnecessary copies and reclaim storage space.

## 🎯 Objectives
- Detect duplicate files based on their content.
- Reduce unnecessary file processing.
- Calculate potential storage savings.
- Safely allow duplicate deletion with confirmation.

## ✨ Features
- Recursive folder scanning
- File-size filtering
- SHA-256 content hashing
- Duplicate group detection
- Storage savings calculation
- Optional duplicate deletion
- Interactive deletion confirmation

## ⚙️ Workflow
1. Select a folder.
2. Scan files recursively.
3. Group files by size.
4. Calculate SHA-256 hashes for potential matches.
5. Identify identical files.
6. Display duplicate groups and wasted space.
7. Optionally delete duplicates after confirmation.

## 🛠️ Technologies Used
- Python
- pathlib
- hashlib
- argparse
- collections

## 📂 Project Structure

```text
smart-duplicate-file-finder/
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation

```bash
git clone https://github.com/ayushman-ece/smart-duplicate-file-finder.git
cd smart-duplicate-file-finder
```

No external packages are required.

## ▶️ Usage

Scan a folder:

```bash
python main.py test_files
```

Scan and optionally delete duplicates:

```bash
python main.py test_files --delete
```

## 🧠 Key Concepts Learned
- SHA-256 hashing
- Binary file reading
- File system traversal
- Dictionary grouping
- Command-line arguments
- File deletion
- Storage calculations
- Exception handling

## ⚠️ Limitations
- Hashing large files can take time.
- Files inaccessible due to permissions may be skipped.
- Deletion mode permanently removes files.
- The first file in each group is retained.

## 🔮 Future Improvements
- Add a graphical interface.
- Export duplicate reports.
- Add file preview before deletion.
- Add progress indicators.
- Support selecting which duplicate to keep.

## 👨‍💻 Author
**Ayushman Tiwari**

GitHub: [ayushman-ece](https://github.com/ayushman-ece)