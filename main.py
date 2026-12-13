# Game Character Yelp — one-line review, pass 2
# Method: review-the-reviewer. Pass 2: first person, Yelp closer
# ("would not... again"), rating carries the verdict.
import os

LINE = (
    "★☆☆☆☆ I have died to the same spike pit 47 times. He calls it "
    "'learning the timing'. Sir, the spikes have learned yours. "
    "Would not be respawned by this man again."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
