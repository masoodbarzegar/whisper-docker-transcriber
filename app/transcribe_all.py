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

def transcribe_file(input_wav):
    """Transcribe with Whisper and return text"""
    model = whisper.load_model("base")
    result = model.transcribe(input_wav)
    return result["text"]

# -------------------
# Get the path from user
input_path = input("Enter the path of an audio file or folder: ").strip()

if not os.path.exists(input_path):
    print(f"[ERROR] Path does not exist: {input_path}")
    exit(1)

if os.path.isfile(input_path):
    # === Single file mode ===
    basename = os.path.splitext(os.path.basename(input_path))[0]
    hq_path = os.path.join(HQ_FOLDER, basename + "_hq.wav")
    denoised_path = os.path.join(HQ_FOLDER, basename + "_hq_denoised.wav")
    transcript_path = os.path.join(OUTPUT_FOLDER, basename + "_transcript.txt")

    convert_to_high_quality(input_path, hq_path)
    reduce_noise(hq_path, denoised_path)
    text = transcribe_file(denoised_path)

    with open(transcript_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"[DONE] Transcript saved to {transcript_path}")

elif os.path.isdir(input_path):
    # === Folder mode ===
    files = [f for f in os.listdir(input_path) if f.lower().endswith((".mp3", ".wav", ".m4a"))]
    if not files:
        print("[ERROR] No audio files found in the folder")
        exit(1)

    transcript_path = os.path.join(OUTPUT_FOLDER, "combined_transcript.txt")

    with open(transcript_path, "w", encoding="utf-8") as f_out:
        for file in files:
            file_path = os.path.join(input_path, file)
            basename = os.path.splitext(file)[0]
            hq_path = os.path.join(HQ_FOLDER, basename + "_hq.wav")
            denoised_path = os.path.join(HQ_FOLDER, basename + "_hq_denoised.wav")

            convert_to_high_quality(file_path, hq_path)
            reduce_noise(hq_path, denoised_path)
            text = transcribe_file(denoised_path)

            # Write separator and transcript
            f_out.write("\n" + "-" * 40 + "\n")
            f_out.write(f"File: {file}\n")
            f_out.write("-" * 40 + "\n")
            f_out.write(text + "\n")

            print(f"[DONE] Processed: {file}")

    print(f"[DONE] Combined transcript saved to {transcript_path}")