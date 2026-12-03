"""Write the make.fun router alibi entry."""

from pathlib import Path


def main():
    alibi = Path(__file__).with_name("alibi.txt").read_text(encoding="utf-8").removesuffix("\n")
    output = Path("/output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_bytes((alibi + "\n").encode("utf-8"))
    print(alibi)


if __name__ == "__main__":
    main()
