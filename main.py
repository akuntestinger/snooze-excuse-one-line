import os

ENTRY = (
    "Your Honor—sorry, alarm—my pillow can confirm I was mid-negotiation "
    "with gravity, so please grant a five-minute recess before sentencing "
    "me to pants."
)


def validate(entry):
    assert 1 <= len(entry) <= 200, "entry must fit the 200-character limit"
    assert "\n" not in entry, "entry must stay on one line"
    assert entry.endswith("."), "entry must be one complete sentence"
    assert entry.count(".") == 1, "entry must contain exactly one sentence"


def main():
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
