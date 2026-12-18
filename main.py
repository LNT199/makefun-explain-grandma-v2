import os

ENTRY = "Gran, I label photos so computers learn: after 10,000 cats, mine still thinks your handbag is one."

def main():
    text = ENTRY
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    print(text)

if __name__ == "__main__":
    main()
