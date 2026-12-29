import argparse
from pathlib import Path
from PIL import Image


def make_square_crop(src: Path, dst: Path) -> None:
    with Image.open(src) as img:
        img = img.convert("RGB")
        width, height = img.size
        side = min(width, height)
        left = (width - side) // 2
        top = (height - side) // 2
        cropped = img.crop((left, top, left + side, top + side))
        dst.parent.mkdir(parents=True, exist_ok=True)
        cropped.save(dst, quality=92)


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a centered 1:1 catalog crop.")
    parser.add_argument("src", type=Path, help="Source poster path")
    parser.add_argument("dst", type=Path, help="Output 1:1 path")
    args = parser.parse_args()
    make_square_crop(args.src, args.dst)


if __name__ == "__main__":
    main()
