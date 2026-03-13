# FileAuraAI

FileAuraAI is an AI-powered file management system that automatically monitors the **Downloads folder** and organizes files into appropriate folders based on their file type.
It helps users keep their system clean and organized by automatically moving files such as documents, images, videos, and music into categorized folders.

---

## Problem Statement

The **Downloads folder often becomes cluttered** because different types of files are stored in the same place.
Over time, it becomes difficult to locate files quickly.

Users usually have to manually sort files into folders, which is time-consuming and inefficient.

---

## Proposed Solution

FileAuraAI solves this problem by **automatically monitoring the Downloads folder in real time**.

Whenever a new file appears, the system:

1. Detects the file.
2. Identifies the file type.
3. Moves the file to the correct folder automatically.

For example:

Downloads/report.pdf → Documents/report.pdf
Downloads/photo.jpg → Images/photo.jpg

---

## Features

* Real-time monitoring of the Downloads folder
* Automatic file organization
* File type detection and classification
* Background system automation
* Lightweight and fast execution

---

## Tech Stack

* Python
* Watchdog (for monitoring file system changes)
* OS Module (file handling and directory management)
* PyInstaller (to convert the program into executable software)

---

## Project Structure

FileAuraAI
│
├── app.py
├── core
│   ├── download_watcher.py
│   └── organizer.py
├── requirements.txt
└── README.md

---

## Installation

Clone the repository:

git clone https://github.com/navyasreekokkonda/FileAuraAI.git

Navigate to the project folder:

cd FileAuraAI

Install dependencies:

pip install -r requirements.txt

Run the program:

python app.py

---

## How It Works

1. The program continuously monitors the Downloads folder.
2. When a new file is detected, it reads the file extension.
3. The file is categorized based on its type.
4. The file is automatically moved into the correct folder such as Documents, Images, Videos, or Music.

---

## Future Improvements

* AI-based file classification
* Duplicate file detection
* Smart file naming using AI
* Natural language search for files
* GUI dashboard for monitoring files

---

## Author

Navyasree Kokkonda
B.Tech CSE
