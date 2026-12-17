import os

TEXT = (
    "My thumb snoozed the alarm nine times in my sleep like it had "
    "its own job. The nine snooze notifications just told me. "
    "Sorry, leaving now."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
