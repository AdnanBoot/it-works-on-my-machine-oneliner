import os


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    entry = (
        "Prod only crashes because it lacks YOLO_SKIP_LOCK=1 in ~/Desktop/.env.final2, "
        "and because AWS refuses to run on 4% battery so low-power mode keeps winning the race condition."
    )
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry + "\n")


if __name__ == "__main__":
    main()
