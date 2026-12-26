"""One Line From Your Suitcase After the Trip - Make.fun text entry.

Writes one deadpan line, spoken by the suitcase itself, to
<output>/entry.txt (UTF-8, one line, 1-160 characters).
"""
import os
import sys

LINE = (
    "You sat on me to close me, stuffed in a snow globe and your "
    "dirty laundry, then left me unopened by the door for a week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.txt")
    with open(dst, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    with open(dst, encoding="utf-8") as f:
        text = f.read().strip()
    assert text == LINE
    assert "\n" not in text and text.strip(), "must be one non-blank line"
    assert 1 <= len(text) <= 160, f"bad length {len(text)}"
    # Re-read as raw bytes to prove the file on disk is valid UTF-8.
    with open(dst, "rb") as f:
        assert f.read().decode("utf-8").strip() == LINE
    print(f"OK entry.txt {len(text)} chars")
    return 0


if __name__ == "__main__":
    sys.exit(main())
