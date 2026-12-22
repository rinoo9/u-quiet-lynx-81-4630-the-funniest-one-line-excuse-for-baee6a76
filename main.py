import os

# One excuse at 9 a.m. becomes the whole floor's uniform by 5 p.m.
EXCUSE = (
    "I told my landlord the pajamas were a $60 work-from-home uniform "
    "at 9 a.m.; by 5 p.m. Mrs. Chen had ordered matching ones for "
    "the whole floor."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
