"""Group-chat reply entry, final set v1: mock-official adjournment."""

import os

ENTRY = "By order of this chat, the argument is adjourned and snacks are now in session."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
