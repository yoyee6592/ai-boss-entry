"""
One Line to Get Hired by an AI Boss.

Draft v2 (revised after review of v1).
Review notes: v1 was generic, with no concrete role or verifiable value.
V2 names the human-in-the-loop role, the specific failure it catches
(confident-but-wrong outputs), judgment when data runs out, and personal
accountability. Local check: 161 characters, single line, within 1-200.
"""

ENTRY = (
    "Hire me as your human-in-the-loop: I'll catch the confident-but-wrong "
    "outputs your models can't see, own the call when the data runs out, "
    "and sign my name to it."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
