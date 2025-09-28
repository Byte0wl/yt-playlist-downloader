import os
import zipfile
import shutil
import json
from flask import Flask, render_template, request, send_file, Response
import yt_dlp
from threading import Thread
from queue import Queue

app = Flask(__name__)

VIDEO_DIR = "video_download"
AUDIO_DIR = "audio_download"
progress_queue = Queue()


# ---------- STEP 1: Playlist Info Fetch ----------
def fetch_playlist_info(playlist_url):
    ydl_opts = {"quiet": True, "extract_flat": False, "skip_download": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(playlist_url, download=False)
    videos = []
    for i, entry in enumerate(info.get("entries", []), start=1):
        videos.append({
            "id": i,
            "title": entry.get("title", f"Video {i}"),
            "url": entry.get("webpage_url", ""),
        })
    return videos


# ---------- STEP 2: Progress Hook ----------
def progress_hook(d):
    if d['status'] == 'downloading':
        progress = {
            "status": "downloading",
            "percent": d.get('_percent_str', '0%'),
            "speed": d.get('_speed_str', '0 KB/s'),
            "eta": d.get('_eta_str', '?s'),
            "filename": os.path.basename(d.get('filename', '')),
            "video_id": d.get("info_dict", {}).get("playlist_index", 0),
        }
        progress_queue.put(progress)

    elif d['status'] == 'finished':
        progress = {
            "status": "finished",
            "filename": os.path.basename(d.get('filename', '')),
            "video_id": d.get("info_dict", {}).get("playlist_index", 0),
        }
        progress_queue.put(progress)


# ---------- STEP 3: Download Function ----------
def download_playlist(playlist_url, choice, resolution=None):
    # Choose folder
    target_dir = AUDIO_DIR if choice == "audio" else VIDEO_DIR
    shutil.rmtree(target_dir, ignore_errors=True)
    os.makedirs(target_dir)

    if choice == "audio":
        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": f"{target_dir}/%(playlist_index)s - %(title)s.%(ext)s",
            "progress_hooks": [progress_hook],
            "postprocessors": [
                {
                    "key": "FFmpegExtractAudio",
                    "preferredcodec": "mp3",
                    "preferredquality": "192",
                }
            ],
        }
    else:
        # Use resolution filter if provided
        fmt = f"bestvideo[height<={resolution}]+bestaudio/best" if resolution else "bestvideo+bestaudio/best"
        ydl_opts = {
            "format": fmt,
            "merge_output_format": "mp4",
            "outtmpl": f"{target_dir}/%(playlist_index)s - %(title)s.%(ext)s",
            "progress_hooks": [progress_hook],
        }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([playlist_url])

    # ✅ Just notify done (ZIP built only when clicked)
    progress_queue.put({"status": "done", "folder": target_dir})


# ---------- STEP 4: Routes ----------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        playlist_url = request.form["playlist_url"]
        choice = request.form["choice"]
        resolution = request.form.get("resolution") if choice == "video" else None

        # Fetch playlist info
        videos = fetch_playlist_info(playlist_url)

        # Start background download
        thread = Thread(target=download_playlist, args=(playlist_url, choice, resolution))
        thread.start()

        return render_template("progress.html", videos=videos)

    return render_template("index.html")


@app.route("/progress")
def progress():
    def generate():
        while True:
            progress = progress_queue.get()
            yield f"data: {json.dumps(progress)}\n\n"
            if progress["status"] == "done":
                break
    return Response(generate(), mimetype="text/event-stream")


@app.route("/download")
def download_zip():
    # Detect which folder to zip
    if os.path.exists(VIDEO_DIR) and os.listdir(VIDEO_DIR):
        target_dir = VIDEO_DIR
        zip_path = "video_downloads.zip"
    else:
        target_dir = AUDIO_DIR
        zip_path = "audio_downloads.zip"

    with zipfile.ZipFile(zip_path, "w") as zipf:
        for root, _, files in os.walk(target_dir):
            for file in files:
                zipf.write(os.path.join(root, file), file)
    return send_file(zip_path, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True, threaded=True)
