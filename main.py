import os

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
