import os
import shutil

# One image: a cat sitting beside a sofa it definitely, absolutely,
# never touched — while the shredded cushion, stuffing and fur say otherwise.
# The image ships in this repository as cat.jpg (1024x1024 JPEG, 140 KB);
# this program copies it out as the entry image.
# The picture itself is the joke: wide innocent eyes, a shredded cushion,
# stuffing on the floor — the cat denies everything.
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "cat.jpg")


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SOURCE, "/output/entry.png")


if __name__ == "__main__":
    main()
