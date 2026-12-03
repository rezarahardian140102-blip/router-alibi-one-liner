"""Write the make.fun router alibi entry."""

from pathlib import Path


def load_alibi():
    return Path(__file__).with_name("alibi.txt").read_text(encoding="utf-8").removesuffix("\n")


def main():
    alibi = load_alibi()
    if not alibi.strip():
        raise ValueError("alibi.txt must contain a non-whitespace alibi line")
    if len(alibi) > 140:
        raise ValueError("alibi.txt alibi line must be at most 140 characters")
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((alibi + "\n").encode("utf-8"))
    print(alibi)


if __name__ == "__main__":
    main()
