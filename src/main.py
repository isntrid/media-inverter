from PIL import Image
from pathlib import Path
import time


def list_files():
    p = Path('.')
    files = list(p.glob('**/*.*'))

    print("Here are the current files you can invert:")
    for i, file in enumerate(files):
        print(f"File {i + 1}: {file}")

    return files


def get_file():
    files = list_files()

    for attempts in range(10):
        file_name = Path(input("What file would you like to invert?: "))

        if file_name in files:
            return file_name

    raise ValueError("Too many failed attempts, try again later.")


def find_type(filename):
    extension = filename.suffix.lower()

    if extension in [".png", ".jfif", ".jpg", ".webp"]:
        image_invert(filename)
    elif extension == ".gif":
        gif_invert(filename)
    else:
        raise ValueError(
            "Invalid file type chosen - only GIFs and images are allowed."
        )


def main():
    file_name = get_file()
    print("Inverting...")

    find_type(file_name)

    print("Inversion completed successfully...")


def invert(media):
    for y in range(media.height):
        for x in range(media.width):
            pixel = media.getpixel((x, y))
            r, g, b = pixel
            media.putpixel((x, y), (255 - r, 255 - g, 255 - b))


def image_invert(filename):
    with Image.open(filename) as image:
        invert(image)
        image.save("inverted.png")


def gif_invert(file_name):
    frames = []

    with Image.open(file_name) as gif:
        try:
            while True:
                gif.seek(gif.tell() + 1)
                frame = gif.convert("RGB")
                invert(frame)
                frames.append(frame)
                gif.seek(gif.tell() + 1)

        except EOFError:
            pass
        frame_count = len(frames)
        duration = gif.info["duration"]

        frames[0].save("inverted.gif",append_images=frames[1:],duration=duration/frame_count, loop=0)


main()