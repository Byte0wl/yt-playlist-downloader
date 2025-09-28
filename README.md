# 🎵 YouTube Playlist Downloader (Flask + yt-dlp)

A simple yet powerful web app built with **Flask** and **yt-dlp** that lets you download entire YouTube playlists or even single video as **MP3 (audio)** or **MP4 (video)** with real-time progress updates.

---

## 🚀 Features

- 📥 **Download Full Playlists** – Fetch all videos from a playlist at once.
- 🎶 **Audio Mode** – Extract and convert videos into high-quality MP3.
- 🎬 **Video Mode** – Download MP4 videos with selectable resolutions (1080p, 720p, 480p, 360p).
- 📊 **Live Progress Tracking** – Real-time progress bars for each video using **Server-Sent Events (SSE)**.
- 📦 **Download All as ZIP** – Once completed, if you want you can download the entire playlist in one ZIP file.
- ✨ **Modern UI** – Responsive and clean design with FontAwesome icons.

---

## 🛠️ Tech Stack

- **Backend:** Flask, yt-dlp, ffmpeg
- **Frontend:** HTML5, CSS3, JavaScript, Bootstrap-like styling
- **Utilities:** zipfile, threading, SSE (progress streaming)

---

## 📂 Project Structure

```
├── app.py# Flask backend with routes and download logic
├── templates/
│ ├── index.html# Homepage (URL input + options)
│ ├── progress.html # Progress tracking page
├── requirements.txt# Python dependencies
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/your-username/yt-playlist-downloader.git
cd yt-playlist-downloader
```

### 2️⃣ Create Virtual Environment (optional but recommended)
```bash
python -m venv venv
source venv/bin/activate # On Linux/Mac
venv\Scripts\activate# On Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

Make sure **ffmpeg** is installed on your system:
- Linux: `sudo apt install ffmpeg`
- MacOS: `brew install ffmpeg`
- Windows: [Download ffmpeg](https://ffmpeg.org/download.html) and add it to PATH.

---

## ▶️ Usage

Run the Flask server:
```bash
python app.py
```

By default, it runs on:
```
http://127.0.0.1:5000/
```

### Steps:
1. Paste a YouTube playlist URL.
2. Choose **Audio (MP3)** or **Video (MP4)**.
3. Select resolution if downloading video.
4. Watch real-time download progress.
5. Download everything as a ZIP once finished.

👉 All downloaded files will be stored in automatically created folders:
- `video_download/` → for MP4 videos
- `audio_download/` → for MP3 audios

---

## 📸 Screenshots

### Homepage
![Homepage](assets/homepage.png)

### Progress Page
![Progress Page](assets/progress.png)

---

## ⚠️ Disclaimer
This tool is for **personal use only**. Please respect YouTube’s Terms of Service and copyright rules.

---

## 📜 License
MIT License © 2025
