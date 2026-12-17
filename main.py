import os

ENTRY = "I'm memory foam: I remember you whispering 'five more minutes' at 6:40, 6:49 and 6:58. I kept the receipts."


def main():
    # Guard the snooze defence: it must stay a single, tightly tucked line.
    if "\n" in ENTRY or len(ENTRY) > 160:
        raise SystemExit("Case dismissed by the duvet: this alibi burst its seams.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
