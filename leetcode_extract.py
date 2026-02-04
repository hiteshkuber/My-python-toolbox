import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "leetcode_discuss_links.txt"

# This regex:
# - finds https://leetcode.com/discuss/post/<number>/<slug>/
# - stops BEFORE another https, HTML tag, quote, space, or junk
pattern = re.compile(
    r"https://leetcode\.com/discuss/post/\d+/[a-zA-Z0-9\-_/]+"
)

with open(INPUT_FILE, "r", encoding="utf-8", errors="ignore") as f:
    data = f.read()

raw_links = pattern.findall(data)

clean_links = set()

for link in raw_links:
    # Hard cleanup for known garbage
    link = link.rstrip("/>\"'#:")
    clean_links.add(link)

# Sort DESCENDING
sorted_links = sorted(clean_links, reverse=True)

with open(OUTPUT_FILE, "w", encoding="utf-8") as out:
    for link in sorted_links:
        out.write(link + "\n")

print(f"Extracted {len(sorted_links)} unique clean links into {OUTPUT_FILE}")
