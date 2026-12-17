import os

ENTRY = (
    "I wrote 'works on my machine' because the truth wouldn't fit in the README: "
    "it runs on one haunted combo of secret env vars, hand-patched libraries, "
    "and a database row I made at 3 a.m. and never documented."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert ENTRY.strip(), "entry must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
