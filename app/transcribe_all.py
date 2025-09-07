import os
import subprocess
import librosa
import soundfile as sf
import noisereduce as nr
import whisper

# Folders
INPUT_FOLDER = "/audio"        # Input audio files
HQ_FOLDER = "/Baudio"          # High quality audio files
OUTPUT_FOLDER = "/output"      # Transcripts
os.makedirs(HQ_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

def convert_to_high_quality(input_path, output_path):
    """Convert audio file to WAV with high quality: 16-bit PCM, 44100 Hz"""
    command = [
        "ffmpeg",
        "-y",
        "-i", input_path,
        "-ar", "44100",
        "-ac", "2",
        "-sample_fmt", "s16",
        output_path
    ]
    subprocess.run(command, check=True)
    print(f"[INFO] Converted: {input_path} -> {output_path}")

def reduce_noise(input_wav, output_wav):
    """Reduce noise with noisereduce"""
    y, sr = librosa.load(input_wav, sr=None)
    reduced = nr.reduce_noise(y=y, sr=sr)
    sf.write(output_wav, reduced, sr)
    print(f"[INFO] Noise reduced: {output_wav}")

def transcribe_file(input_wav, output_txt):
    """Transcribe with Whisper and save text"""
    model = whisper.load_model("base")  # or "small", "medium"
    result = model.transcribe(input_wav)
    with open(output_txt, "w", encoding="utf-8") as f:
        f.write(result["text"])
    print(f"[INFO] Transcribed: {input_wav} -> {output_txt}")

# -------------------
# Get the path of the audio file from the user
input_path = input("Enter the path of the audio file: ").strip()

# Check if the file exists
if not os.path.isfile(input_path):
    print(f"[ERROR] File does not exist: {input_path}")
    exit(1)

# Prepare the paths for the intermediate and output files
basename = os.path.splitext(os.path.basename(input_path))[0]
hq_path = os.path.join(HQ_FOLDER, basename + "_hq.wav")
denoised_path = os.path.join(HQ_FOLDER, basename + "_hq_denoised.wav")
transcript_path = os.path.join(OUTPUT_FOLDER, basename + "_transcript.txt")

# Execute the steps
convert_to_high_quality(input_path, hq_path)
reduce_noise(hq_path, denoised_path)
transcribe_file(hq_path, transcript_path)

print("[DONE] Processing complete!")
