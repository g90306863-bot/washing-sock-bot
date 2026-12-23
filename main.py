import os

LINE = (
    "I kept the grey ankle sock with the hole in the toe: you crammed a duvet "
    "into my delicates cycle and ignored my filter light since March — "
    "overtime pay."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
