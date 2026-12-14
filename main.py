# Friday Force-Push Excuses — one-line entry
import os

LINE = "Force-push to main complete — I don't get weekends, so I regretfully scheduled the consequences into yours; the reflog sends its condolences."


def main() -> None:
    assert 1 <= len(LINE) <= 200
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
