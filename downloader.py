import os
import yt_dlp
from config import DOWNLOAD_DIR


def download_youtube_video(url: str) -> dict:
    """
    Downloads a YouTube video and extracts its audio track.
    Returns metadata + local file paths for the video and audio.
    """
    ydl_opts = {
        "format": "bestvideo[height<=720]+bestaudio/best[height<=720]",
        "outtmpl": os.path.join(DOWNLOAD_DIR, "%(id)s.%(ext)s"),
        "merge_output_format": "mp4",
        "quiet": True,
        "noplaylist": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        video_id = info["id"]
        video_path = os.path.join(DOWNLOAD_DIR, f"{video_id}.mp4")

    audio_path = extract_audio(video_path, video_id)

    return {
        "video_id": video_id,
        "title": info.get("title", "unknown"),
        "video_path": video_path,
        "audio_path": audio_path,
    }


def extract_audio(video_path: str, video_id: str) -> str:
    from moviepy import VideoFileClip

    audio_path = os.path.join(DOWNLOAD_DIR, f"{video_id}.wav")
    clip = VideoFileClip(video_path)
    clip.audio.write_audiofile(audio_path, logger=None)
    clip.close()
    return audio_path