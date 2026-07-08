import whisper

model = whisper.load_model("base")

result = model.transcribe("audio/proteinbrownie.mp4")

transcript = result["text"]

with open("transcripts/proteinbrownie.txt", "w", encoding="utf-8") as f:
    f.write(transcript)

print("Transcript saved successfully!")