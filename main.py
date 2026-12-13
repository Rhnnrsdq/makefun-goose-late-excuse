import os

LINE = "Sorry I'm late: a goose sat on my bike seat outside No. 42 for 20 minutes, and her owner refused to move her: \"She only sits on people she respects.\""


def main():
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
