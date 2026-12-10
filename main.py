import os

# One-line story: Mara, a forger for forty years, signs her own name for
# the first time. The turn is forgery -> honesty; the ending lands when
# the guard calls that signature the most honest he has ever seen.
STORY = "After forty years forging signatures, Mara signed her own name for the first time on her release papers, and the guard checking it said it was the most honest signature he had ever seen."

def main():
    # The gate requires 1 to 240 characters, not only whitespace.
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"story must be 1-240 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
