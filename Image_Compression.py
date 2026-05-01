from pathlib import Path

from PIL import Image


def process_images(input_dir, output_dir, quality=80):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    if not input_dir.exists():
        raise FileNotFoundError(f"Input directory does not exist: {input_dir}")

    thumb_dir = output_dir / "thumbs"
    large_dir = output_dir / "large"

    thumb_dir.mkdir(parents=True, exist_ok=True)
    large_dir.mkdir(parents=True, exist_ok=True)

    extensions = {".jpg", ".jpeg", ".png", ".JPG", ".JPEG", ".PNG"}

    for image_path in input_dir.iterdir():
        if image_path.suffix not in extensions:
            continue

        with Image.open(image_path) as img:
            # WebP does not support every source mode directly.
            if img.mode not in ("RGB", "L"):
                img = img.convert("RGB")

            base_name = image_path.stem

            large_img = img.copy()
            large_img.thumbnail((2560, 2560))
            large_img.save(large_dir / f"{base_name}.webp", "WEBP", quality=quality)

            thumb_img = img.copy()
            thumb_img.thumbnail((600, 600))
            thumb_img.save(thumb_dir / f"{base_name}_thumb.webp", "WEBP", quality=60)

        print(f"Processed: {image_path.name} -> WebP + thumbnail")


if __name__ == "__main__":
    base_dir = Path(__file__).resolve().parent
    my_photos = base_dir / "my_raw_photos"
    web_assets = base_dir / "new_photos"

    process_images(my_photos, web_assets)
