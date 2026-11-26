# The Best Advice I Ever Got — make.fun entry
# One sentence: the best advice ever received, from someone who actually gave it.
import os

LINE = "My first boss told me: never answer the angry email tonight — the draft you write at midnight is a resignation letter."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
