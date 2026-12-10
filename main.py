import os

# One-line SOL/USD call for December 11, 2026: exact close, one catalyst.
# The entry text is a single sentence; the scorer reads entry.txt verbatim.
TEXT = "SOL closes December 11 at $58.90 as the hawkish Fed's two 2027 hikes keep risk off and the post-CPI slide extends below $60."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)

if __name__ == "__main__":
    main()
