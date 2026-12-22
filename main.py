import os

EXCUSE = (
    "My landlord said the 6 a.m. fire alarm was just a drill, "
    "so I treated the whole day as practice too and stayed in my pajamas for emergency preparedness."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
