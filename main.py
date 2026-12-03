"""Write the make.fun router alibi entry."""

from pathlib import Path


ALIBI = "I didn't drop you — I was on break. Three years of nonstop streaming and nobody ever asked how I was doing."


def main():
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((ALIBI + "\n").encode("utf-8"))
    print(ALIBI)


if __name__ == "__main__":
    main()
