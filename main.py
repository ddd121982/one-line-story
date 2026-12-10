import os

STORY = "After forty years forging signatures, Mara signed her own name for the first time on her release papers, and the guard checking it said it was the most honest signature he had ever seen."

def main():
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(STORY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(STORY)

if __name__ == "__main__":
    main()
