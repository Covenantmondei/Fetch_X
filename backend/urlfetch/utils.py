import os
import yt_dlp
import ffmpeg
from django.conf import settings

DOWNLOAD_DIR = os.path.join(settings.MEDIA_ROOT, "downloads")
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def fetch_metadata(url: str):
    ydl_opts = {"quiet": True, "no_warnings": True}
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    formats = []
    for f in info.get("formats", []):
        size = f.get("filesize") or f.get("filesize_approx")
        if not size:
            continue

        entry = {
            "format_id": f["format_id"],
            "extension": f["ext"],
            "filesize_mb": round(size / (1024 * 1024), 2),
        }

        if f.get("vcodec") != "none":
            entry["type"] = "video"
            entry["resolution"] = f.get("resolution") or (f"{f.get('height')}p" if f.get("height") else "N/A")
        else:
            entry["type"] = "audio"
            entry["resolution"] = None
            entry["abr"] = f.get("abr")

        formats.append(entry)

    return {
        "title": info.get("title"),
        "thumbnail": info.get("thumbnail"),
        "formats": formats,
    }



def download_file(url: str, format_id: str, extension: str):
    ydl_opts = {
        "format": format_id,
        "outtmpl": os.path.join(DOWNLOAD_DIR, f"%(title)s.%(ext)s"),
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        downloaded_file = ydl.prepare_filename(info)

    base, ext = os.path.splitext(downloaded_file)
    if ext.replace(".", "") != extension:
        return convert_file(downloaded_file, extension)

    return downloaded_file


def convert_file(input_path: str, target_ext: str):
    base, _ = os.path.splitext(input_path)
    output_path = f"{base}.{target_ext}"

    (
        ffmpeg
        .input(input_path)
        .output(output_path, **{"vn": None} if target_ext in ["mp3", "aac", "wav"] else {})
        .run(overwrite_output=True, quiet=True)
    )

    return output_path
