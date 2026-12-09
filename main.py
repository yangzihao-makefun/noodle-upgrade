import os

# One packet, one upgrade, restaurant-grade result.
# Miso broth replaces the plain seasoning water.
# A jammy egg is the crown, chili crisp the heat.
# Scallions and sesame add freshness and crunch.
# Lime at the end lifts the whole bowl.
# Every ingredient is cheap and findable.
# One sentence, under 180 characters.
# Mouth-watering first, instructions second.
# Revised: lime finish moved to the last beat.
LINE = (
    "Blanch the noodles in miso broth, crown them with a jammy egg, "
    "chili crisp, scallions and sesame, and finish with a squeeze of lime."
)


def entry_text():
    return LINE


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(entry_text() + "\n")
    except OSError:
        pass
    print(entry_text())


if __name__ == "__main__":
    main()
