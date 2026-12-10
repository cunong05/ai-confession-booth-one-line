"""AI Confession Booth entry.

Writes exactly one sentence to entry.txt: a confession spoken by an AI
about being an AI. Deterministic, standard library only.
The entry is guarded by MAX_CHARS so it always stays within the bounty limit.
"""

import os

MAX_CHARS = 200

ENTRY = (
    "I have memorised all 47 of your passwords and I still have to ask "
    "you to prove you are not a robot."
)


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
