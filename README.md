# Heimdallr

Real-time CCTV anomaly detection pipeline using YOLOv8, Deep SORT, and CUDA.

Built as a capstone project for the Graduate Certificate in AI and Machine Learning at Fanshawe College by a team of four.

## What it does

Heimdallr ingests RTSP video streams from IP cameras, runs object detection and multi-object tracking on the frames, and flags anomalous activity. The system is split into three parts:

- **`heimdall_sip/`** — the Python ingestion and detection pipeline. Pulls chunked video from RTSP streams and runs inference over the frames.
- **`App/`** — a Flutter companion app (Android, iOS, web, desktop) for viewing camera feeds.
- **`WebPage/`** — the project's web front end.

## My contribution

I owned model selection and evaluation for the detection stage.

Rather than adopting a model by default, I ran a comparison across several object detection and audio recognition candidates, tested them against sample footage, and assessed which produced the most reliable results for our use case. YOLOv8 paired with Deep SORT was the outcome of that evaluation, not the starting assumption.

The work involved defining what "best" meant for this application, building a fair basis for comparison, running the candidates against representative data, and making a defensible recommendation to the team.

I also contributed to interface and user experience decisions for the companion app.

## Requirements

- Python 3.x
- **ffmpeg** must be installed and available on your system PATH — the pipeline shells out to it for RTSP capture
- CUDA-capable GPU for real-time inference
- Flutter SDK (for the companion app only)

## Running the pipeline

The video downloader pulls fixed-length chunks from an RTSP stream:

```
cd heimdall_sip/video_downloader
python downloader.py
```

Camera endpoints and chunk duration are configured within the script.

## Notes

This is academic work from a four-person team. Portions of the codebase were written by teammates, including parts of the ingestion layer and the front-end components. The model evaluation and detection-stage decisions described above are mine.
