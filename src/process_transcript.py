import json
from pathlib import Path
from ollama import chat

# Read transcript
transcript_file = "transcripts/proteinbrownie.txt"

with open(transcript_file, "r", encoding="utf-8") as f:
    transcript = f.read()

# Prompt
prompt = f"""
You are a voice journal assistant.

Analyze the transcript and return ONLY valid JSON.

Rules:

Title:
- Maximum 5 words.
- Concise and descriptive.
- Prefer noun phrases.
- Do not use verbs like Start, Create, Build, Consider.
- Avoid words like Concept, Idea, Discussion, Notes.

Summary:
- Extract the most important facts, plans, tasks, decisions, and ideas.
- Write bullets as if they were personal notes.
- Prefer concrete statements over abstract observations.

Good examples:
- Research ingredient costs
- Test protein brownie recipes
- Explore gym partnerships
- Consider subscription boxes

Bad examples:
- Market Potential Identified
- Business Opportunity Exists
- Healthy Snack Needs Identified

Tags:
- Return 3 to 7 tags.
- Each tag must be a single English word.
# - Words inside a tag MUST be separated by spaces.
# - Never concatenate words.
# - Never use camelCase.
# - Never use PascalCase.
# - Never use formats like:
#   "BakeryIdea"
#   "BusinessPlan"
#   "ProteinSnack"

# Correct examples:
#   "Bakery Idea"
#   "Business Plan"
#   "Protein Snack"

Return ONLY valid JSON in this format:

{{
  "title": "",
  "summary": [],
  "tags": []
}}

Transcript:
{transcript}
"""

# Call Ollama
response = chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

# Extract model output
output = response["message"]["content"]

# Convert JSON string -> Python dictionary
data = json.loads(output)

# Create output filename
transcript_path = Path(transcript_file)
output_file = f"processed/{transcript_path.stem}.json"

# Save processed result
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)

print(f"Saved to {output_file}")