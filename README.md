<div align="center">

# 🎵 SetCover CLI — DevVertex Global

### ⚡ Auto Audio Cover Art & Metadata Embedder for Termux & Linux

[![Organization](https://img.shields.io/badge/Org-DevVertex%20Global-00E5FF?style=for-the-badge&logo=github)](https://github.com/DevVertex-Global)
[![Python](https://img.shields.io/badge/Python-3.x-FFD43B?style=for-the-badge&logo=python&logoColor=black)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Termux%20%7C%20Linux-FF2E93?style=for-the-badge&logo=android&logoColor=white)](https://termux.dev/)
[![License](https://img.shields.io/badge/License-Open%20Source-00E676?style=for-the-badge)](#)

**A lightweight CLI tool that automatically embeds a cover image as album/cover artwork into all audio files inside a target folder with a single command.**

</div>

---

## 📌 What This Tool Does

Instead of manually adding cover art to dozens or hundreds of audio files one by one:

1. Displays a colored **DevVertex Global** ASCII banner and repository link when launched.
2. Scans your **current working directory** and automatically detects the first available image file (no specific filename or renaming required).
3. Embeds that image directly into the metadata (`APIC` / cover art tag) of every supported audio file in that same folder.
4. Prints a clear status log for each processed file and shows the total count of updated tracks.

---

## ✨ Key Features

* 🎨 **Custom Terminal Banner:** Shows a colorful **DevVertex Global** header on startup.
* 🖼️ **Any Image Name & Format:** Works with any filename and formats such as `.jpg`, `.jpeg`, `.png`, `.webp`, `.bmp`, `.gif`, and `.tiff`.
* 🎧 **Multiple Audio Formats:** Supports `.mp3`, `.m4a`, `.flac`, `.ogg`, and `.opus`.
* ⚡ **Batch Processing:** Updates multiple audio files in one run.
* 🛠️ **One-Script Setup (`install.sh`):** Installs required dependencies (`python` and `mutagen`) and registers the global `setcover` command.

---

## 📁 Folder & File Structure

### 1. Project Repository Folder (Tool Files)
Keep the tool's source and setup files together in your project folder (for example, `SetCover/`):

```text
SetCover/
├── setcover.py    # Main Python script that finds the image and embeds cover art
├── install.sh     # Setup script that installs dependencies and creates the 'setcover' command
└── README.md      # Documentation and usage guide
