\# 🎥 AI Video Intelligence Pipeline



A multimodal pipeline that downloads a YouTube video and extracts three layers of understanding: transcription, sentiment, and scene structure.



!\[Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat\&logo=python\&logoColor=white)

!\[Whisper](https://img.shields.io/badge/Whisper-ASR-black?style=flat)

!\[PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat\&logo=pytorch\&logoColor=white)

!\[OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat\&logo=opencv\&logoColor=white)



\## What it does

1\. Downloads a YouTube video (`yt-dlp`) and extracts its audio track

2\. Transcribes speech to text with timestamps (`openai-whisper`)

3\. Runs sentiment analysis on each transcript segment (`transformers`, DistilBERT-SST2)

4\. Detects scene changes via HSV histogram comparison between sampled frames (`OpenCV`)

5\. Extracts top keywords from the transcript

6\. Outputs one unified JSON report combining all four layers



\## Setup

\\`\\`\\`bash

git clone https://github.com/abinaya-232001/ai-video-intelligence-pipeline.git

cd ai-video-intelligence-pipeline

pip install -r requirements.txt

\\`\\`\\`

You also need \*\*ffmpeg\*\* installed on your system (required by both Whisper and moviepy):

\- macOS: `brew install ffmpeg`

\- Ubuntu: `sudo apt install ffmpeg`

\- Windows: download from ffmpeg.org and add to PATH



\## Usage

\\`\\`\\`bash

python main.py "https://www.youtube.com/watch?v=VIDEO\_ID" --model base

\\`\\`\\`

Output report is saved to `output/<video\_id>\_report.json`.



\## Example output shape

\\`\\`\\`json

{

&#x20; "video\_id": "abc123",

&#x20; "title": "Example Video",

&#x20; "sentiment\_summary": { "overall": "POSITIVE", "positive\_pct": 68.4, "negative\_pct": 31.6 },

&#x20; "scene\_count": 12,

&#x20; "top\_keywords": \[{"word": "example", "count": 9}]

}

\\`\\`\\`



\## Design notes

\- Scene detection uses HSV histogram correlation, not a deep model — chosen deliberately for speed and to keep the pipeline explainable and dependency-light. A production version could swap in PySceneDetect or a learned shot-boundary model.

\- Sentiment is analyzed per transcript segment, not per scene — combining sentiment timeline with scene timeline is a natural next step.



\## Limitations

\- YouTube downloading depends on `yt-dlp`, which can break when YouTube changes its site — not guaranteed stable long-term.

\- Whisper on CPU is slow; a GPU or the `tiny`/`base` model is recommended for testing.

\- Sentiment model only outputs POSITIVE/NEGATIVE (binary), no neutral class.

\- Not intended for commercial use against YouTube content — respect YouTube's Terms of Service.



\## License

MIT

