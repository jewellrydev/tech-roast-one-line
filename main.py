import os

ENTRY = "AI was supposed to replace us all, yet it still needs the cloud, a data center, and a small power plant just to spell 'definitely' wrong."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
