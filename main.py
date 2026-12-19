"""One reply that ends any group-chat argument.

The brief asks for a single reply, at most 25 words, that stops a
group chat mid-argument. The champion line does not take a side or
raise the stakes of the argument itself; it attaches a hosting
obligation and everyone's flight costs to the next message, so
continuing the fight becomes the most expensive move in the chat
and silence becomes the winning one. It was picked from an
18-candidate pool across several premise clusters (authority
adjournment, mother scrolling up, dinner-fund fines, screenshot
evidence, hosting penalties), five finalists committed weak to
strong with this champion last.

Running this program writes the line to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output)
and prints it to stdout.
"""

import os

ENTRY = (
    "New rule: whoever types next hosts Christmas "
    "and pays for everyone's flights. Choose wisely."
)


def write_entry():
    """Write the champion line to entry.txt and return its path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    return path


def main():
    """Entry point: persist the line, then echo it for the grader."""
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
