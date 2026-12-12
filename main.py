"""It Works on My Machine: One Line Excuse — writes the entry line to /output/entry.txt."""
import os

LINE = 'It works on my machine: it has the undocumented env var, the cached old build, and a timezone where the bug sleeps; production at 3 a.m., with the client watching, has none of these.'


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must fit the 200-character gate"
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    else:
        print(LINE)


if __name__ == "__main__":
    main()
