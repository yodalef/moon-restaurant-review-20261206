# One-Sentence Moon Restaurant Review: one sentence reviewing the Moon as a restaurant, in the voice of a diner who has just eaten there, for the make.fun competition.
# The single comic idea is the tasting menu: rocks, elegantly plated.
# The program writes the entry text to /output/entry.txt.
import os

TEXT = "Three stars: the crater-view table was superb, the service was slow because the waiter kept floating away, and the tasting menu is just rocks, elegantly plated."
LIMIT = 240


def entry():
    text = TEXT.strip()
    assert text, "entry text must not be empty"
    assert len(text) <= LIMIT, f"entry is {len(text)} chars, limit {LIMIT}"
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(entry())


if __name__ == "__main__":
    main()
