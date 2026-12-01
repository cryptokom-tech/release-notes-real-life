import os

ENTRY = "Patch 2.1: coffee reheated 3 times, forgotten in the microwave twice. User now drinks it cold and rebrands it iced."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt mismatch"
    assert 1 <= len(written) <= 160, "gate: length"
    assert written.strip(), "gate: whitespace only"
    assert "\n" not in written and "\r" not in written, "gate: single line"


if __name__ == "__main__":
    main()
