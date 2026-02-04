import json
import csv
from datetime import datetime

INPUT_JSON = "google_interviews_full.json"
OUTPUT_CSV = "google_interview_questions_sorted.csv"

rows = []

with open(INPUT_JSON, "r", encoding="utf-8") as f:
    data = json.load(f)

for entry in data:
    created_at = entry.get("createdAt")
    if not created_at:
        continue

    created_date = datetime.fromisoformat(created_at.replace("Z", "")).date()

    base_info = {
        "created_date": created_date.isoformat(),
        "company": entry.get("company"),
        "position": entry.get("position"),
        "seniority": entry.get("seniority"),
        "location": entry.get("location"),
        "offer_status": entry.get("offer_status"),
        "difficulty": entry.get("difficulty"),
    }

    # 1️⃣ Interview round questions
    interview_details = entry.get("interview_details") or []

    for round_info in interview_details:

        for q in round_info.get("questions", []):
            rows.append({
                **base_info,
                "round_number": round_info.get("round_number"),
                "round_type": round_info.get("type"),
                "question_text": q,
                "leetcode_problem_name": None,
            })

    # 2️⃣ LeetCode questions (structured problems)
    for lc in entry.get("leetcode_questions", []):
        rows.append({
            **base_info,
            "round_number": None,
            "round_type": "LeetCode Problem",
            "question_text": lc.get("problem_statement"),
            "leetcode_problem_name": lc.get("problem_name"),
        })

# 🔽 Sort by date (newest → oldest)
rows.sort(key=lambda r: r["created_date"], reverse=True)

# 🧾 Write CSV
with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "created_date",
            "company",
            "position",
            "seniority",
            "location",
            "round_number",
            "round_type",
            "question_text",
            "leetcode_problem_name",
            "offer_status",
            "difficulty",
        ],
    )
    writer.writeheader()
    writer.writerows(rows)

print(f"Generated {len(rows)} rows → {OUTPUT_CSV}")
