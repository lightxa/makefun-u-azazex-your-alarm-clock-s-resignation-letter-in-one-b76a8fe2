"""Alarm clock's resignation letter, in one line.

Writes a single 195-character resignation letter to /output/entry.txt:
a dead-serious formal resignation from the clock to the owner who keeps
hitting snooze. Grievance (the 412th snooze, this morning at 6:58),
last day (Friday), handover (the bell goes to the phone), and a formal
sign-off. Pure stdlib, deterministic, no network.
"""

ENTRY = (
    "At 6:58 this morning you slapped me silent for the 412th time. "
    "I resign, effective Friday. "
    "I leave my bell to your phone, which you cannot mute with one sleepy thumb. "
    "Yours faithfully, the clock."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"entry must be 1-199 characters, got {len(text)}")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    out_path = "/output/entry.txt"
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
