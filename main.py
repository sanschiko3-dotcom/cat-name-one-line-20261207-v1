import os

TEXT = (
    "Mochi \u2014 named after the rice cake, because he is soft, round, "
    "and permanently stuck to whatever he sits on."
)


def main():
    # Gate: one line, one sentence — a cat's name and why it's called that.
    assert "\n" not in TEXT.strip(), "entry must be a single line"
    assert TEXT.count(".") == 1, "entry must be a single sentence"
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
