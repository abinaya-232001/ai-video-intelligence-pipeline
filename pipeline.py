import json
import os
from datetime import datetime

from config import OUTPUT_DIR, WHISPER_MODEL_SIZE
from downloader import download_youtube_video
from transcriber import transcribe_audio
from sentiment_analyzer import analyze_segments, aggregate_sentiment
from scene_detector import detect_scenes
from content_summarizer import extract_keywords


def run_pipeline(youtube_url: str, whisper_model: str = WHISPER_MODEL_SIZE) -> dict:
    print(f"[1/4] Downloading video: {youtube_url}")
    media = download_youtube_video(youtube_url)

    print(f"[2/4] Transcribing audio (Whisper: {whisper_model}) ...")
    transcript = transcribe_audio(media["audio_path"], model_size=whisper_model)

    print("[3/4] Running sentiment analysis on transcript segments ...")
    enriched_segments = analyze_segments(transcript["segments"])
    sentiment_summary = aggregate_sentiment(enriched_segments)

    print("[4/4] Detecting scene changes ...")
    scenes = detect_scenes(media["video_path"])
    keywords = extract_keywords(transcript["full_text"])

    report = {
        "video_id": media["video_id"],
        "title": media["title"],
        "processed_at": datetime.utcnow().isoformat(),
        "language": transcript["language"],
        "transcript_segments": enriched_segments,
        "sentiment_summary": sentiment_summary,
        "scene_changes": scenes,
        "scene_count": len(scenes),
        "top_keywords": keywords,
    }

    output_path = os.path.join(OUTPUT_DIR, f"{media['video_id']}_report.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"\nDone. Report saved to: {output_path}")
    return report