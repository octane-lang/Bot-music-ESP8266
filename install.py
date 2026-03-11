import sys
import subprocess

REQUIRED_MODULES = ["discord", 
                    "youtube_dl", 
                    "yt-dlp", 
                    "ffmpeg", 
                    "requests",
                    "colorama"]

def install_missing_modules():
    """
    Cek apakah semua modul sudah terinstal, jika belum, install secara otomatis.
    """
    for module in REQUIRED_MODULES:
        try:
            __import__(module)
        except ImportError:
            print(f"📦 Module '{module}' belum terinstal. Menginstal sekarang...")
            subprocess.check_call([sys.executable, "-m", "pip", "install", module])

install_missing_modules()

import discord
import youtube_dl
import ffmpeg
import requests
import colorama

print("✅ Semua modul telah diinstal.")
