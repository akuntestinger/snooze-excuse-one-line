import os

ENTRY = (
    "Your Honor—sorry, alarm—my pillow can confirm I was mid-negotiation "
    "with gravity, so please grant a five-minute recess before sentencing "
    "me to pants."
)


def main():
    assert 1 <= len(ENTRY) <= 200, "entry must fit the 200-character limit"
    assert "\n" not in ENTRY, "entry must stay on one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
