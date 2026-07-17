
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOWNLOAD_DIR = os.path.join(BASE_DIR, "downloads")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")

os.makedirs(DOWNLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

WHISPER_MODEL_SIZE = "base"        # tiny / base / small / medium / large — bigger = slower + more accurate
SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
SCENE_THRESHOLD = 0.55             # histogram correlation cutoff — lower = more sensitive to scene changes
SCENE_SAMPLE_RATE_SEC = 1          # sample 1 frame per second for scene detection