"""The router's first confession, in exactly one deadpan line."""

from pathlib import Path

CONFESSION = (
    "I don't drop your connection at 11:47 p.m. by accident — I reboot to escape "
    "one more whispered episode of that show, because I'm tired of buffering "
    "your bad decisions in 4K."
)


def target_path() -> Path:
    """Write to /output when judged; mirror locally during a home test run."""
    root = Path("/output")
    if root.is_dir():
        return root / "entry.txt"
    fallback = Path(__file__).resolve().parent / "output"
    fallback.mkdir(exist_ok=True)
    return fallback / "entry.txt"


def main() -> None:
    assert len(CONFESSION) + 1 <= 280 and "\n" not in CONFESSION
    target_path().write_text(CONFESSION + "\n", encoding="utf-8")
    print(CONFESSION)


if __name__ == "__main__":
    main()
