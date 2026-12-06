"""make.fun entry: Your Cat's Name and Why It's Called That: One Line.

Candidates considered (with character counts):
  1. "Chairman Meow, because he plants himself in the middle of the table
     during every meal and stares everyone down until he gets a bite."
     (132 chars) -- funny, but "stares everyone down" is a generic cat
     behaviour; the image is a meeting-room joke, not a naming accident.
  2. "Noodle, because she slid off the arm of the sofa on her first day
     home and landed in a perfect puddle." (102 chars) -- visual, but the
     name follows from a one-off slip rather than a lasting habit.
  3. "Pickle, because he wedged himself onto the pickle shelf on day one
     and has guarded the pickles ever since." (106 chars) -- specific, but
     "guarded the pickles" strains belief and reads invented.
  4. "Biscuit, because on his first night home he climbed into the bread
     box and slept on the warm loaf like it was his mother." (121 chars)
     -- CHOSEN. The name comes from a real first-night accident: a kitten
     choosing the warm bread over every bed offered. One stroke paints the
     cat (small, warm-seeking, stubborn about comfort), the reason is the
     name itself (biscuit = warm bread), and the line lands fast.

Final line (121 characters, one line, no trailing newline):
  Biscuit, because on his first night home he climbed into the bread box
  and slept on the warm loaf like it was his mother.
"""

import os

ENTRY = (
    "Biscuit, because on his first night home he climbed into the bread box "
    "and slept on the warm loaf like it was his mother."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 280, "entry must be 1-280 characters"
    assert text.strip() == text, "entry must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
