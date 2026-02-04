import requests
import json
import time

# -----------------------------
# USER INPUT
# -----------------------------
BEARER_TOKEN = input("Enter your Bearer token: ").strip()

HEADERS = {
    "Authorization": f"Bearer {BEARER_TOKEN}",
    "Accept": "application/json, text/plain, */*",
    "Accept-Encoding": "gzip, deflate, br, zstd",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8,mr;q=0.7",
    "Connection": "keep-alive",
    "DNT": "1",
    "Origin": "https://www.interviewlog.top",
    "Referer": "https://www.interviewlog.top/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "sec-ch-ua": '"Chromium";v="140", "Not=A?Brand";v="24", "Google Chrome";v="140"',
    "sec-ch-ua-mobile": "?0",
    "sec-ch-ua-platform": '"Windows"'
}

# -----------------------------
# CONFIGURATION
# -----------------------------
BASE_LIST_URL = "https://interviewinsights.duckdns.org/interviews/"
COMPANY = "Google"
SORT_BY = "date_desc"
LIMIT = 100
OUTPUT_FILE = "google_interviews_full.json"
REQUEST_DELAY = 0.2
MAX_RETRIES = 5
TIMEOUT = 10  # seconds

# -----------------------------
# STEP 1: Fetch all public summaries with pagination and retries
# -----------------------------
all_experiences = []
skip = 0
total_count = None

print("Fetching public interview summaries...")

while True:
    list_url = f"{BASE_LIST_URL}?company={COMPANY}&sort_by={SORT_BY}&skip={skip}&limit={LIMIT}"
    
    # Retry logic for each summary page
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            response = requests.get(list_url, headers=HEADERS, timeout=TIMEOUT)
            response.raise_for_status()
            data = response.json()
            break
        except requests.RequestException as e:
            print(f"Attempt {attempt} failed for summary page skip={skip}: {e}")
            time.sleep(2)
    else:
        print(f"Skipping summary page skip={skip} after {MAX_RETRIES} failed attempts")
        skip += LIMIT
        continue

    experiences = data.get("experiences", [])
    if total_count is None:
        total_count = data.get("total_count", 0)

    all_experiences.extend(experiences)
    print(f"Fetched {len(all_experiences)}/{total_count} summaries...")

    if skip + LIMIT >= total_count:
        break

    skip += LIMIT
    time.sleep(REQUEST_DELAY)

print(f"Total public summaries fetched: {len(all_experiences)}")

# -----------------------------
# STEP 2: Fetch detailed data for each interview with retries
# -----------------------------
print("Fetching detailed interview data with Bearer token...")

all_details = []

for idx, exp in enumerate(all_experiences, 1):
    interview_id = exp.get("_id")
    if not interview_id:
        continue
    
    detail_url = f"{BASE_LIST_URL}{interview_id}"
    
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            resp = requests.get(detail_url, headers=HEADERS, timeout=TIMEOUT)
            resp.raise_for_status()
            all_details.append(resp.json())
            print(f"[{idx}/{len(all_experiences)}] Fetched details for {interview_id}")
            break
        except requests.RequestException as e:
            print(f"[{idx}/{len(all_experiences)}] Attempt {attempt} failed for {interview_id}: {e}")
            time.sleep(2)
    else:
        print(f"[{idx}/{len(all_experiences)}] Skipping {interview_id} after {MAX_RETRIES} failed attempts")

    time.sleep(REQUEST_DELAY)

# -----------------------------
# STEP 3: Save all detailed interviews to JSON
# -----------------------------
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
    json.dump(all_details, f, indent=2, ensure_ascii=False)

print(f"All detailed interviews saved to {OUTPUT_FILE}")
