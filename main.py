"""One-Line Recipe for the Perfect Bowl of Ramen.

One line, at most 180 characters, written to entry.txt.
Cookable as written: broth, timing, seasoning, topping, trick.
"""
import os

# Trimmed the ingredient list to keep every required element
# inside the limit, and put the joke in the overnight trick
# so the line stays cookable first and funny second.
TEXT = (
    "Simmer pork bones & ginger 4 hrs, whisk in miso & sesame "
    "oil, boil noodles 90 sec, top with jammy egg & nori "
    "\u2014 chill broth overnight so the fat sets like your ex's heart."
)


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 180, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
