import os

LINE = "My Wi-Fi ghosts me mid-sentence, gaslights me with full bars, then charges me rent for the privilege of buffering."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
