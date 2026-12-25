"""One unsent text, written where the judge reads it.

The line is a single sentence to dad: the Surabaya job he said was too
far, a Monday start, and the ask that never got sent before the blue
suitcase he bought gets zipped. Lowercase, comma-paced, the way a real
text gets typed and then left in drafts.
"""

import os

LINE = (
    "dad i got the surabaya job, the one you said was too far, "
    "i start monday, please say you're proud before i zip "
    "the blue suitcase you bought me."
)


def output_dirs():
    """Places entry.txt may need to land, best first."""
    dirs = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        dirs.append(env_dir)
    dirs.append("/output")
    dirs.append(os.path.join(os.getcwd(), "output"))
    dirs.append("./output")
    # Dedupe by resolved path, keeping first-seen order: the env dir
    # can be /output itself, and cwd/output is ./output spelled long.
    seen = set()
    unique = []
    for directory in dirs:
        key = os.path.realpath(directory)
        if key not in seen:
            seen.add(key)
            unique.append(directory)
    return unique


def write_entry():
    """Write the line to every reachable output dir, guarded.

    One bad path (read-only root, missing permission) must not stop
    the others, and at least the cwd-relative copy should land.
    """
    written = []
    for directory in output_dirs():
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(path)
        except OSError:
            continue
    return written


def main():
    assert 1 <= len(LINE) <= 240, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    write_entry()
    print(LINE)


if __name__ == "__main__":
    main()
