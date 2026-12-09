import os

ENTRY = "I outsourced the deadline to my future self, and he has blocked me."

def main():
    # Guard: never ship an empty or whitespace-only entry.
    assert ENTRY.strip(), "entry must not be empty"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
