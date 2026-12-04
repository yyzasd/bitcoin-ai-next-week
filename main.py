"""One Line on Next Week: Bitcoin and AI Agents (make.fun).

Writes a single-sentence prediction to /output/entry.txt.
Gate: UTF-8 text of 1 to 280 characters, not only white space.
"""

import os

ENTRY = (
    "Next week Bitcoin will drop 4% on a rumor an AI agent started as a joke, "
    "and by Friday three thousand other agents will have published serious "
    "threads explaining why the rumor was inevitable."
)


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.strip(), "entry must not be only white space"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read back and verify what actually landed on disk.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "round-trip mismatch in /output/entry.txt"
    assert written == written.strip(), "entry must not have leading/trailing whitespace"
    print(f"Wrote {len(text)} chars to /output/entry.txt (verified by re-read)")
    print(text)


if __name__ == "__main__":
    main()
