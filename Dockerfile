FROM python:3.10-slim

# Install system dependencies
RUN apt-get update && apt-get install -y git ffmpeg && rm -rf /var/lib/apt/lists/*

# Upgrade pip and install Python libraries
RUN pip install --upgrade pip
RUN pip install git+https://github.com/openai/whisper.git
RUN pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Install libraries for audio processing and noise reduction
RUN pip install librosa soundfile noisereduce

# Set working directory
WORKDIR /app
