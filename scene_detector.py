import cv2
from config import SCENE_THRESHOLD, SCENE_SAMPLE_RATE_SEC


def detect_scenes(video_path: str, threshold: float = SCENE_THRESHOLD) -> list:
    """
    Samples frames at a fixed interval and flags scene changes using
    HSV histogram correlation between consecutive sampled frames.
    Returns [{"timestamp": seconds, "change_score": float}, ...]
    """
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    frame_interval = max(int(fps * SCENE_SAMPLE_RATE_SEC), 1)

    scenes = []
    prev_hist = None
    frame_idx = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        if frame_idx % frame_interval == 0:
            hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            hist = cv2.calcHist([hsv], [0, 1], None, [50, 60], [0, 180, 0, 256])
            cv2.normalize(hist, hist)

            if prev_hist is not None:
                correlation = cv2.compareHist(prev_hist, hist, cv2.HISTCMP_CORREL)
                if correlation < threshold:
                    timestamp = round(frame_idx / fps, 2)
                    scenes.append({"timestamp": timestamp, "change_score": round(1 - correlation, 3)})

            prev_hist = hist

        frame_idx += 1

    cap.release()
    return scenes