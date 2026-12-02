🎵 SetCover CLI

Automatically Embed Album Artwork into Your Audio Files

SetCover is a lightweight Python-based command-line utility by DevVertex Global that automatically embeds cover images into audio file metadata.

Instead of manually adding album artwork to individual tracks, SetCover scans your current working directory, detects an available image, and embeds it into supported audio files in one execution.

Designed primarily for Termux and Linux environments, SetCover makes managing audio album artwork simple and efficient.

---

✨ Features

- 🎨 Custom Terminal Banner – Displays a colorful DevVertex Global banner when launched.
- 🖼️ Automatic Image Detection – Automatically finds the first supported image in the current directory.
- 🎧 Multiple Audio Formats – Supports MP3, M4A, FLAC, OGG, and OPUS file extensions.
- 📁 Batch Processing – Processes multiple audio files in a single execution.
- 🔄 Automatic Metadata Embedding – Embeds artwork directly into audio metadata.
- 🧹 Artwork Replacement – Replaces existing embedded artwork in supported formats where implemented.
- 📊 Processing Status – Displays individual success or error messages for each audio file.
- ⚡ Simple Installation – Includes an installation script to configure the "setcover" command.

---

📂 Supported Formats

Audio Formats

Format| Extension
MPEG Audio| ".mp3"
MPEG-4 Audio| ".m4a"
Free Lossless Audio Codec| ".flac"
Ogg Vorbis| ".ogg"
Ogg Opus| ".opus"

Image Formats

Image Format| Extension
JPEG| ".jpg", ".jpeg"
PNG| ".png"
WebP| ".webp"
Bitmap| ".bmp"
GIF| ".gif"
TIFF| ".tiff"

Note: Image and audio extension recognition does not guarantee that every format combination is supported by every audio container or metadata implementation. Individual files may fail during processing.

---

📋 Requirements

- Termux or a Linux-based environment
- Python 3
- pip
- Mutagen Python library

The installation script automatically attempts to install Python and Mutagen.

---

🚀 Installation

1. Clone the Repository

git clone https://github.com/DevVertex-Global/setcover.git

2. Navigate to the Project Directory

cd setcover

3. Run the Installer

chmod +x install.sh
./install.sh

The installer will:

1. Check for the Python environment.
2. Install Python if necessary.
3. Install the Mutagen library.
4. Create the "setcover" executable.
5. Register the command in the configured binary directory.

After installation, you can use "setcover" from any directory.

Note: The included installer is primarily configured for Termux. Standard Linux users may need to install dependencies manually and configure the executable path.

---

💻 Usage

Step 1: Prepare Your Music Folder

Place your audio files and at least one supported image in the same directory.

Example:

Music/
├── cover.jpg
├── song1.mp3
├── song2.mp3
├── song3.flac
├── song4.m4a
└── song5.ogg

Step 2: Open the Music Directory

cd Music

Step 3: Execute SetCover

setcover

That's it!

SetCover automatically detects an image and embeds it into the supported audio files in the current directory.

---

⚙️ How It Works

SetCover follows a simple automated workflow:

1. Displays the DevVertex Global terminal banner.
2. Scans the current working directory.
3. Searches for the first supported image file, sorted alphabetically by filename (case-insensitive).
4. Reads the selected image into memory.
5. Identifies supported audio files in the same directory.
6. Embeds the image into each audio file using Mutagen.
7. Displays processing results for individual files.
8. Reports the total number of successfully processed audio files.

Metadata Handling

SetCover uses format-specific metadata methods:

- MP3: ID3 APIC cover artwork frame.
- M4A: MP4 "covr" metadata atom.
- FLAC: Embedded FLAC picture metadata.
- OGG: Base64-encoded "METADATA_BLOCK_PICTURE" metadata.

---

📁 Project Structure

setcover/
│
├── setcover.py    # Main Python application
├── install.sh     # Installation script
└── README.md      # Project documentation

---

⚠️ Important Notes

- Keep at least one supported image in the target directory.
- SetCover processes files in the current directory, not recursively through subdirectories.
- If multiple images exist, the alphabetically first matching image is selected.
- Existing artwork may be replaced during processing.
- Processing errors for individual files are displayed in the terminal.
- Always keep a backup of important audio files before modifying their metadata.
- The number of successfully processed files is displayed when execution finishes.

---

🛠️ Technologies Used

- Python 3 – Core programming language.
- Mutagen – Audio metadata manipulation.
- Bash – Installation automation.
- ANSI Escape Codes – Colored terminal output.

---

👨‍💻 Developer

DevVertex Global

GitHub: https://github.com/DevVertex-Global

Repository: https://github.com/DevVertex-Global/setcover

---

📜 License

Please refer to the repository for licensing information.

---

<p align="center">
  **Made with ❤️ by DevVertex Global**
</p>