"""One packet, one genius upgrade: instant noodles, finished like a ramen bar."""

import os

PARTS = [
    "Finish with a spoonful of black garlic oil, ",
    "its bitter-sweet smoke curling through the steam, ",
    "and the flat broth turns dark, fragrant, ",
    "a midnight ramen bar in a bowl.",
]

# The four beats of the upgrade: the spoonful, the smoke, the turn, the bar.
ENTRY = "".join(PARTS)

MAX_CHARS = 180


def build_entry():
    text = "".join(PARTS)
    assert len(text) <= MAX_CHARS, "entry too long"
    return text


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
