import os

TEXT = (
    "refactor(core): renamed getData2 to fetchDataProperly across 47 files "
    "at 3am; tests pass, nobody asked, and utils.py somehow lost 200 lines "
    "I can't explain."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
