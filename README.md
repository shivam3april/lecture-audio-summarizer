# Lecture Audio Summarizer
A Python tool that turns a recorded lecture into a transcript, a short summary, keywords and likely exam questions, and saves them as a TXT or PDF report.

## Features
- Transcribes audio/video (mp3, wav, m4a, mp4, opus) using OpenAI Whisper (runs offline)
- Generates a summary (Short, Medium or Detailed)
- Extracts the top keywords
- Creates likely exam questions from important sentences
- Shows lecture duration and word count
- Exports the report as PDF or TXT
- Simple Tkinter GUI that doesn't freeze while processing

## How it works
Audio file -> Whisper transcription -> sentence and word scoring -> summary, keywords, questions -> TXT/PDF report

## Project structure
LectureSummarizer/
|-- transcriber.py   (audio to text with Whisper)
|-- summarizer.py    (summary, keywords, questions)
|-- exporter.py      (TXT and PDF reports)
|-- main.py          (command-line pipeline)
|-- app.py           (Tkinter GUI)
|-- requirements.txt

## Requirements
- Python 3.10 - 3.12 recommended
- ffmpeg installed on your system
- Libraries: openai-whisper, fpdf2 (tkinter comes with Python)

## Installation
1. Install ffmpeg (Windows: `winget install ffmpeg`)
2. Create and activate a virtual environment:
   python -m venv venv
   venv\Scripts\activate
3. Install the libraries:
   pip install -r requirements.txt

## Usage
GUI:
python app.py
Command line:
python main.py Recording.m4a
Reports are saved in the `output/` folder.

## Limitations
- The summary is extractive (it selects existing sentences)
- Works best with clear audio and at least 8-10 sentences
- Long lectures take time to transcribe on a normal laptop

## Future scope
- Abstractive summaries using an AI model
- Hindi/English mixed lecture support
- Timestamps for each topic
- Web version using Streamlit

## Screenshots
![GUI screenshot](Screenshot_GUI.png)
![PDF report](Report_PDF.png)
## Author
Shivam Kundu