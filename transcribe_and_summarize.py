# transcribe_and_summarize.py
from pydub import AudioSegment
import whisper
import argparse
import os

# ===== Set FFmpeg path (important for Windows) =====
AudioSegment.converter = r"C:\ffmpeg-tools-2025-01-01-git-d3aa99a4f4\bin\ffmpeg.exe"

# ===== Function to transcribe audio =====
def transcribe_audio(file_path, model_name="base"):
    model = whisper.load_model(model_name)
    print(f"Transcribing: {file_path}")
    result = model.transcribe(file_path)
    transcript = result["text"]
    return transcript

# ===== Function to summarize text =====
def summarize_text(text, max_length=500):
    # Simple placeholder summarization (for beginners)
    sentences = text.split(".")
    summary = ". ".join(sentences[:3])  # Take first 3 sentences
    return summary

# ===== Main =====
def main():
    parser = argparse.ArgumentParser(description="Lecture Voice-to-Notes")
    parser.add_argument("--input", type=str, required=True, help="Path to lecture audio")
    parser.add_argument("--whisper_model", type=str, default="base", help="Whisper model: tiny, base, small, medium, large")
    args = parser.parse_args()

    # Transcribe
    transcript = transcribe_audio(args.input, model_name=args.whisper_model)

    # Summarize
    summary = summarize_text(transcript)

    # Save files
    base_name = os.path.splitext(os.path.basename(args.input))[0]
    with open(f"{base_name}_transcript.txt", "w", encoding="utf-8") as f:
        f.write(transcript)
    with open(f"{base_name}_summary.txt", "w", encoding="utf-8") as f:
        f.write(summary)

    print(f"Transcript saved: {base_name}_transcript.txt")
    print(f"Summary saved: {base_name}_summary.txt")

if __name__ == "__main__":
    main()
