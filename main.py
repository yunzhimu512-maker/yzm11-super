import os

# One-line useless-superpower pitch (86 chars, under the 140 limit):
# the "power" is knowing how many socks a dryer has eaten, and it is
# useless because it only works after the dryer has eaten the speaker's
# own socks. Stated as a deadpan first-person claim rather than a list,
# so it reads as a pitch, not a riddle with an answer.
LINE = "I can tell exactly how many socks a dryer has eaten, but only after it has eaten mine."


def write_output():
    for path in ("/output/entry.txt", "./output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE + "\n")
            return path
        except OSError:
            continue
    raise RuntimeError("could not write output")


if __name__ == "__main__":
    write_output()
