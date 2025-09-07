# Whisper Docker Transcriber

🐍 A Dockerized Python project showcasing audio preprocessing (FFmpeg, Librosa, Noisereduce) and transcription with OpenAI Whisper.

---

## Features

* Convert audio files to high-quality WAV (16-bit PCM, 44.1kHz)
* Apply noise reduction using **noisereduce**
* Transcribe audio with **OpenAI Whisper**
* Support for both **single file** and **batch folder processing**
* Fully containerized with **Docker + Docker Compose**

---

## Tech Stack

* **Python 3.10**
* **Whisper** (OpenAI)
* **Librosa** / **SoundFile** / **Noisereduce**
* **FFmpeg**
* **Docker & Docker Compose**

---

## Project Structure

```
.
├── app/
│   └── transcribe_all.py   # Main Python script
├── audio/                  # Input audio files
├── Baudio/                 # Processed high-quality audio
├── output/                 # Transcripts
├── Dockerfile              # Docker build file
├── docker-compose.yml      # Service definition
├── requirements.txt        # Python dependencies
└── README.md               # Documentation
```

---

## Usage with Docker

### 1. Build the Docker image

```bash
docker-compose build
```

### 2. Start the container

```bash
docker-compose up -d
```

### 3. Enter the container

```bash
docker exec -it whisper-app bash
```

### 4. Run the script

Process a single file:

```bash
python transcribe_all.py /audio/myfile.mp3
```

Process all files in a folder:

```bash
python transcribe_all.py /audio
```

---

## Usage Locally (without Docker)

### 1. Create a virtual environment

```bash
python -m venv venv
source venv/bin/activate   # On Linux/Mac
venv\Scripts\activate      # On Windows
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the script

```bash
python app/transcribe_all.py /path/to/audio/or/folder
```

---

## Output

* Processed audio files → saved in `/Baudio`
* Transcripts → saved in `/output`

If a folder is processed, all transcripts will be merged into **one text file**, separated by markers:

```
---------
filename_1
---------
Transcript text...

---------
filename_2
---------
Transcript text...
```

---

## GitHub Topics

`python` · `docker` · `whisper` · `speech-to-text` · `audio-processing` · `portfolio`

---

## License

MIT License
