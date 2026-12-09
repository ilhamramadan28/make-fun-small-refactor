import os

ENTRY = "refactor: small refactor, 214 files changed, 0 of them understood"

# Gate self-check: one line, 1-140 chars, not only whitespace.
assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 140 and ENTRY.strip()

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
