import os

LINE = (
    "Mom's chicken soup: leave the onion skin on so the broth turns gold, "
    "skim nothing, and let it barely blip for two hours — the fat pearls "
    "on top are how she says 'eat, you're thin' without words."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
