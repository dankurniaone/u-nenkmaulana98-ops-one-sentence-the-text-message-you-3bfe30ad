"""One sentence: the text message that was never sent."""

import os
from pathlib import Path

# Second pass: pin it to that night and keep the both-hands picture.
# One sentence, no explanation tacked on.
LINE = (
    "I never told you the soup was awful that night because you carried "
    "it in with both hands, looking so proud."
)


def write_entry() -> None:
    """Write the sentence where the judge reads it, guarding each path."""
    targets = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        targets.append(Path(env_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(Path("output/entry.txt"))
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
