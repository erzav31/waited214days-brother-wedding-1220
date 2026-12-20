import os

LINE = "Dad said 'never apologize first,' so I waited 214 days to text my brother back, and he replied with a wedding invitation I wasn't on."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
