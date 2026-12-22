import os


def excuse():
    return (
        "My landlord texted that today's fire alarm was just a drill, "
        "so I treated the whole day as one: I stayed in my pajamas, "
        "saving getting dressed for the real performance, with an audience."
    )


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(excuse() + "\n")


if __name__ == "__main__":
    main()
