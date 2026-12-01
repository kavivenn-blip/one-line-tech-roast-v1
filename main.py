"""One-Line Tech Roast — make.fun entry.

Writes a single roast line about technology/AI to /output/entry.txt.
Deterministic: the same bytes on every run. No network, no dependencies
beyond the Python standard library.
"""

import os
from pathlib import Path

TEXT = (
    "The AI recruiter rejected my CV in 0.3 seconds, then emailed to ask "
    "why I never applied \u2014 and shortlisted the email instead."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Gate bounty: /output/entry.txt harus UTF-8 1-160 karakter, bukan
    # hanya spasi. Gagalkan run sendiri daripada menulis teks tak sah.
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise ValueError(
            f"teks {len(TEXT)} code point, di luar gate 1-160: {TEXT!r}"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(TEXT, encoding="utf-8", newline="")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
