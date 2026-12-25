import os

# One unsent text. The setup stays as it was because it already worked:
# dad, the Surabaya job he called too far, Monday, his blue suitcase.
# The ending now asks for the words that were never said, not just a call.
MESSAGE = (
    "dad i got the surabaya job, the one you said was too far, "
    "i start monday, please say you're proud before i zip "
    "the blue suitcase you bought me."
)


def write_entry():
    # Gate is 1 to 240 characters and one sentence. Fail loudly here
    # rather than ship a line the scorer would refuse.
    assert 1 <= len(MESSAGE) <= 240
    assert MESSAGE.count(".") == 1 and MESSAGE.endswith(".")
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(out_dir)
    for target in ["/output", "output"]:
        if target not in targets:
            targets.append(target)
    for target in targets:
        try:
            os.makedirs(target, exist_ok=True)
            with open(os.path.join(target, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(MESSAGE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
