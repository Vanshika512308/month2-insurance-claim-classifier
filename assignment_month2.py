# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.
print("Start small. Ship something.")
import time
import csv
import json
from llm import ask

INPUT_FILE = "claims.csv"
OUTPUT_FILE = "classified_claims.json"


def classify_claim(description):
    prompt = f"""

You are an insurance claim classifier.

Analyze the claim description and classify:

1. claim_type (motor, property, liability, ambiguous)
2. tone (calm, frustrated, urgent)
3. legal_action (yes or no)

Return ONLY valid JSON in this format:

{{
    "claim_type": "",
    "tone": "",
    "legal_action": ""
}}

Rules:
- Return ONLY JSON
- Do not include explanations
- Do not use markdown or code blocks

Claim Description:
{description}
"""

    response = ask(messages=[{"role": "user", "content": prompt}])
    content = response.choices[0].message.content
    content = content.replace("```json", "")
    content = content.replace("```", "")
    content = content.strip()
    
    try:
        return json.loads(content)
    except Exception:
        print("Could not parse model response:")
        print(content)
        return {"claim_type": "unknown", "tone": "unknown", "legal_action": "unknown"}


def main():
    results = []
    with open(INPUT_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            claim_id = row["claim_id"]
            description = row["description"]
            print(f"Processing claim {claim_id}...")
            classification = classify_claim(description)
            time.sleep(15)
            results.append(
                {
                    "claim_id": claim_id,
                    "description": description,
                    "claim_type": classification["claim_type"],
                    "tone": classification["tone"],
                    "legal_action": classification["legal_action"],
                }
            )
    with open(OUTPUT_FILE, "w", encoding="utf-8") as outfile:
        json.dump(results, outfile, indent=4)
    print(f"\nDone! Results saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
