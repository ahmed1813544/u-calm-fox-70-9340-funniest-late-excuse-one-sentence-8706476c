import os

LINE = "Sorry I'm late \u2014 my smartwatch staged a coup, locked the front door, and won't let me out until I hit 10,000 steps."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not (1 <= len(LINE) <= 199) or not LINE.strip():
        raise SystemExit("entry fails the 1-199 char gate")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
