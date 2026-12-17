import os

# One believable-but-ridiculous excuse text (19 words, under the 180-char gate).
LINE = "Boss, sorry — woke spooning my laptop, Slack open; attended the 8am in my dreams. Logging on; mark dream-me present."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
