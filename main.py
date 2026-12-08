import os

SENTENCE = (
    "Finish with a spoonful of black garlic oil, its bitter-sweet smoke "
    "curling through the steam, and the flat broth turns dark, fragrant, "
    "a midnight ramen bar in a bowl."
)


def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
