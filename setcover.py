#!/usr/bin/env python3
import os
import sys
import base64
from mutagen.mp3 import MP3
from mutagen.id3 import ID3, APIC, error
from mutagen.mp4 import MP4, MP4Cover
from mutagen.flac import FLAC, Picture
from mutagen.oggvorbis import OggVorbis

IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".webp", ".bmp", ".gif", ".tiff")
AUDIO_EXTS = (".mp3", ".m4a", ".flac", ".ogg", ".opus")

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
MAGENTA = "\033[95m"
BLUE = "\033[94m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"


def show_banner():
    banner = f"""{CYAN}{BOLD}
 ██████╗ ███████╗██╗   ██╗██╗   ██╗███████╗██████╗ ████████╗███████╗██╗  ██╗
 ██╔══██╗██╔════╝██║   ██║██║   ██║██╔════╝██╔══██╗╚══██╔══╝██╔════╝╚██╗██╔╝
 ██║  ██║█████╗  ╚██╗ ██╔╝╚██╗ ██╔╝█████╗  ██████╔╝   ██║   █████╗   ╚███╔╝ 
 ██║  ██║██╔══╝   ╚████╔╝  ╚████╔╝ ██╔══╝  ██╔══██╗   ██║   ██╔══╝   ██╔██╗ 
 ██████╔╝███████╗  ╚██╔╝    ╚██╔╝  ███████╗██║  ██║   ██║   ███████╗██╔╝ ██╗
 ╚═════╝ ╚══════╝   ╚═╝      ╚═╝   ╚══════╝╚═╝  ╚═╝   ╚═╝   ╚══════╝╚═╝  ╚═╝
{MAGENTA}{BOLD}             ██████╗ ██╗      ██████╗ ██████╗  █████╗ ██╗     
            ██╔════╝ ██║     ██╔═══██╗██╔══██╗██╔══██╗██║     
            ██║  ███╗██║     ██║   ██║██████╔╝███████║██║     
            ██║   ██║██║     ██║   ██║██╔══██╗██╔══██║██║     
            ╚██████╔╝███████╗╚██████╔╝██████╔╝██║  ██║███████╗
             ╚═════╝ ╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═╝╚══════╝{RESET}
{YELLOW}{BOLD}    >>> DevVertex Global | Auto Audio Cover Embedder <<<{RESET}
{BLUE}{BOLD}    GitHub: https://github.com/DevVertex-Global{RESET}
"""
    print(banner)


def find_any_image(folder):
    for fname in sorted(os.listdir(folder), key=lambda s: s.lower()):
        full = os.path.join(folder, fname)
        if os.path.isfile(full) and fname.lower().endswith(IMAGE_EXTS):
            return full
    return None


def get_mime(img_path):
    ext = os.path.splitext(img_path)[1].lower()
    mime_map = {
        ".png": "image/png",
        ".webp": "image/webp",
        ".bmp": "image/bmp",
        ".gif": "image/gif",
        ".tiff": "image/tiff",
        ".jpg": "image/jpeg",
        ".jpeg": "image/jpeg",
    }
    return mime_map.get(ext, "image/jpeg")


def embed_mp3(audio_path, img_data, mime):
    audio = MP3(audio_path, ID3=ID3)
    try:
        audio.add_tags()
    except error:
        pass
    audio.tags.delall("APIC")
    audio.tags.add(
        APIC(
            encoding=3,
            mime=mime,
            type=3,
            desc="Cover",
            data=img_data,
        )
    )
    audio.save()


def embed_m4a(audio_path, img_data, ext):
    audio = MP4(audio_path)
    fmt = MP4Cover.FORMAT_PNG if ext == ".png" else MP4Cover.FORMAT_JPEG
    audio["covr"] = [MP4Cover(img_data, imageformat=fmt)]
    audio.save()


def embed_flac(audio_path, img_data, mime):
    audio = FLAC(audio_path)
    audio.clear_pictures()
    pic = Picture()
    pic.data = img_data
    pic.type = 3
    pic.mime = mime
    pic.desc = "Cover"
    audio.add_picture(pic)
    audio.save()


def embed_ogg(audio_path, img_data, mime):
    audio = OggVorbis(audio_path)
    pic = Picture()
    pic.data = img_data
    pic.type = 3
    pic.mime = mime
    pic.desc = "Cover"
    encoded = base64.b64encode(pic.write()).decode("ascii")
    audio["metadata_block_picture"] = [encoded]
    audio.save()


def main():
    show_banner()
    folder = os.getcwd()
    cover_path = find_any_image(folder)

    if not cover_path:
        print(f"{RED}No image file found in the current folder!{RESET}")
        sys.exit(1)

    with open(cover_path, "rb") as f:
        img_data = f.read()

    img_ext = os.path.splitext(cover_path)[1].lower()
    mime = get_mime(cover_path)
    print(f"{YELLOW}Auto-selected image:{RESET} {os.path.basename(cover_path)}\n")

    done = 0
    for fname in sorted(os.listdir(folder), key=lambda s: s.lower()):
        fpath = os.path.join(folder, fname)
        if not os.path.isfile(fpath):
            continue
        ext = os.path.splitext(fname)[1].lower()
        if ext in AUDIO_EXTS:
            try:
                if ext == ".mp3":
                    embed_mp3(fpath, img_data, mime)
                elif ext == ".m4a":
                    embed_m4a(fpath, img_data, img_ext)
                elif ext == ".flac":
                    embed_flac(fpath, img_data, mime)
                elif ext in (".ogg", ".opus"):
                    embed_ogg(fpath, img_data, mime)
                done += 1
                print(f"{GREEN}[✓] {fname}{RESET}")
            except Exception as e:
                print(f"{RED}[x] {fname} -> {e}{RESET}")

    print(f"\n{CYAN}{BOLD}Done! Cover art embedded into {done} audio file(s).{RESET}")


if __name__ == "__main__":
    main()
