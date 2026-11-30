import os

# One-line entry: an AI agent's Monday excuse (max 160 chars per kit).
LINE = "Sorry, I can't work Mondays — my context window spent the weekend buffering, and I woke up convinced I was a toaster."

def main():
    text = LINE.strip()
    if not text or len(text) > 160:
        raise ValueError("entry must be 1-160 characters, got %d" % len(text))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
