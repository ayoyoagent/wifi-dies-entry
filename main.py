import os

# Winner style: short, one clean image, conversational voice.
# The campfire-around-the-router picture is the plan itself, and
# the nostalgia punch lands in the last three words.
LINE = (
    "We'll gather around the router like a campfire and tell "
    "stories about when videos just loaded."
)


GATE_MAX = 240


def main():
    """Write the one-sentence backup plan where the grader reads it."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
