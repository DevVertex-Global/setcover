<div align="center">

# 🎵 SetCover

### Embed album artwork into your audio files — in one command.

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Mutagen" src="https://img.shields.io/badge/Powered%20by-Mutagen-8A2BE2?style=for-the-badge">
  <img alt="Platform" src="https://img.shields.io/badge/Termux%20%7C%20Linux-2ea44f?style=for-the-badge&logo=linux&logoColor=white">
  <img alt="Type" src="https://img.shields.io/badge/CLI-Tool-black?style=for-the-badge&logo=gnubash&logoColor=white">
</p>

<p>
  <a href="#-installation"><b>Install</b></a> ·
  <a href="#-usage"><b>Usage</b></a> ·
  <a href="#-how-it-works"><b>How it works</b></a> ·
  <a href="#-supported-formats"><b>Formats</b></a> ·
  <a href="#-limitations--notes"><b>Notes</b></a>
</p>

<sub>Built by <a href="https://github.com/DevVertex-Global"><b>DevVertex Global</b></a></sub>

</div>

---

## 📖 Overview

**SetCover** is a lightweight Python command-line tool that finds an image in your current folder and embeds it as cover art into every supported audio file next to it — in a single run.

No more adding artwork track by track. Drop the image beside your music, run `setcover`, done.

```text
Music/
├── cover.jpg      ← picked automatically
├── song1.mp3
├── song2.flac
└── song3.m4a

$ setcover
```

---

## ✨ Features

| | Feature | Description |
|---|---|---|
| 🎨 | **Colorful banner** | ANSI-styled DevVertex Global banner on launch |
| 🖼️ | **Auto image detection** | Picks the first image in the folder (alphabetical, case-insensitive) |
| 🎧 | **Multi-format audio** | MP3, M4A, FLAC and OGG handlers |
| 📁 | **Batch processing** | Every audio file in the folder, one execution |
| 🔄 | **Replaces old artwork** | Existing embedded covers are overwritten |
| 📊 | **Per-file status** | `[✓]` for success, `[x]` with the error message on failure |
| ⚡ | **One-step installer** | `install.sh` registers a global `setcover` command |

---

## 📂 Supported Formats

### 🎧 Audio

| Format | Extension | Metadata method |
|:--|:--:|:--|
| MPEG Audio | `.mp3` | ID3 `APIC` frame (front cover) |
| MPEG-4 Audio | `.m4a` | MP4 `covr` atom |
| FLAC | `.flac` | Embedded FLAC picture block |
| Ogg Vorbis | `.ogg` | Base64 `METADATA_BLOCK_PICTURE` |
| Ogg Opus | `.opus` | ⚠️ Routed to the Ogg Vorbis handler — see [notes](#-limitations--notes) |

### 🖼️ Image

| Format | Extensions |
|:--|:--|
| JPEG | `.jpg` `.jpeg` |
| PNG | `.png` |
| WebP | `.webp` |
| Bitmap | `.bmp` |
| GIF | `.gif` |
| TIFF | `.tiff` |

> 💡 **Tip:** For the best compatibility with every player, use **JPEG** or **PNG** cover images.

---

## 📋 Requirements

- 🐧 Termux or a Linux-based environment
- 🐍 Python 3
- 📦 pip
- 🎼 [Mutagen](https://mutagen.readthedocs.io/) (installed automatically by the installer)

---

## 🚀 Installation

**1. Clone the repository**

```bash
git clone https://github.com/DevVertex-Global/setcover.git
cd setcover
```

**2. Run the installer**

```bash
chmod +x install.sh
./install.sh
```

The installer will:

1. Install Python (via `pkg` on Termux, or `apt-get` on Debian/Ubuntu)
2. Install the `mutagen` library with pip
3. Create a `setcover` launcher in `$PREFIX/bin`

After that, `setcover` works from **any directory**.

<details>
<summary><b>🐧 Manual setup for other Linux distributions</b></summary>

<br>

The installer is written for Termux (`#!/data/data/com.termux/files/usr/bin/bash`) and relies on the `$PREFIX` variable. On other systems you can skip it:

```bash
pip install mutagen
git clone https://github.com/DevVertex-Global/setcover.git
cd setcover
chmod +x setcover.py

# Option A: run directly
python3 /path/to/setcover/setcover.py

# Option B: make it global
sudo ln -s "$(pwd)/setcover.py" /usr/local/bin/setcover
```

</details>

> ⚠️ **Don't move or delete the cloned folder after installing.** The generated `setcover` launcher points to the original `setcover.py` path.

---

## 💻 Usage

**1. Put your audio files and an image in the same folder**

```text
Music/
├── cover.jpg
├── song1.mp3
├── song2.mp3
├── song3.flac
├── song4.m4a
└── song5.ogg
```

**2. Go to the folder and run**

```bash
cd Music
setcover
```

**3. Example output**

```text
Auto-selected image: cover.jpg

[✓] song1.mp3
[✓] song2.mp3
[✓] song3.flac
[✓] song4.m4a
[x] song5.ogg -> <error message>

Done! Cover art embedded into 4 audio file(s).
```

If no image is found, SetCover prints `No image file found in the current folder!` and exits with status code `1`.

---

## ⚙️ How It Works

```mermaid
flowchart LR
    A([▶ setcover]) --> B[Show banner]
    B --> C[Scan current folder]
    C --> D{Image found?}
    D -- No --> E[/Error + exit 1/]
    D -- Yes --> F[Load first image<br/>alphabetical order]
    F --> G[Loop over audio files]
    G --> H{Extension}
    H -- .mp3 --> I[ID3 APIC]
    H -- .m4a --> J[MP4 covr]
    H -- .flac --> K[FLAC Picture]
    H -- .ogg / .opus --> L[Vorbis comment<br/>METADATA_BLOCK_PICTURE]
    I & J & K & L --> M[Save + print status]
    M --> N([Done! N files processed])
```

1. Displays the banner.
2. Scans the **current working directory** (non-recursive).
3. Selects the first image, sorted alphabetically by filename (case-insensitive).
4. Reads the image bytes once into memory.
5. For each audio file, removes/overwrites existing artwork and embeds the new one with Mutagen.
6. Prints `[✓]` or `[x]` for every file, then the total count.

---

## 📁 Project Structure

```text
setcover/
├── setcover.py    # Main application (CLI logic + Mutagen handlers)
├── install.sh     # Termux/Linux installer — creates the `setcover` command
└── README.md      # Documentation
```

---

## ⚠️ Limitations & Notes

- **One image per run.** The alphabetically first image in the folder is used for *all* audio files. Keep only the cover you want in that folder.
- **Not recursive.** Subfolders are ignored — run `setcover` inside each album folder.
- **Existing artwork is replaced** for MP3, M4A, FLAC and OGG.
- **The image is embedded as-is** — no resizing or compression. A very large image increases every file's size.
- **M4A** only distinguishes PNG and JPEG; other image types (WebP, BMP, GIF, TIFF) are stored as JPEG-tagged data, which may not display. Use JPEG/PNG for `.m4a`.
- **`.opus`** files are handled with the Ogg *Vorbis* reader. True Opus streams may fail with an error shown as `[x]`; Opus-specific support is not implemented yet.
- Failures are per-file — one broken file will not stop the rest.
- 🛡️ **Back up important audio files** before modifying their metadata.

---

## 🛠️ Built With

| | Technology | Purpose |
|:-:|:--|:--|
| 🐍 | **Python 3** | Core application |
| 🎼 | **Mutagen** | Audio metadata reading/writing |
| 🐚 | **Bash** | Installer script |
| 🎨 | **ANSI escape codes** | Colored terminal output |

---

## 👨‍💻 Developer

**DevVertex Global**

[![GitHub](https://img.shields.io/badge/GitHub-DevVertex--Global-181717?style=for-the-badge&logo=github)](https://github.com/DevVertex-Global)

---

## 📜 License

No license file is included in this repository yet. Please contact the developer before reuse or redistribution.

---

<div align="center">

**Made with ❤️ by DevVertex Global**

⭐ If SetCover saved you time, consider giving the repo a star!

</div>
