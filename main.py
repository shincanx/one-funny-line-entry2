"""One Funny Line (entry 2): write a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os

LINE = "My therapist says I use humour as a defence mechanism, which is rich coming from a woman who charges $200 an hour to nod."


def main():
    # Gate check, mirroring the sealed scorer: 1-200 chars, not only whitespace.
    if not (1 <= len(LINE) <= 200) or not LINE.strip() or "\n" in LINE:
        raise ValueError("line fails the 1-200 character single-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
