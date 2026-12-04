from PIL import Image, ImageEnhance
import io

from config import MAX_IMAGE_SIZE


def process_image(image_bytes):

    image = Image.open(
        io.BytesIO(image_bytes)
    ).convert("RGB")

    # Resize large images
    image.thumbnail(
        (MAX_IMAGE_SIZE, MAX_IMAGE_SIZE)
    )

    # Improve contrast
    enhancer = ImageEnhance.Contrast(image)

    image = enhancer.enhance(1.2)

    # Improve brightness
    enhancer = ImageEnhance.Brightness(image)

    image = enhancer.enhance(1.05)

    # Convert to JPEG
    output = io.BytesIO()

    image.save(
        output,
        format="JPEG",
        quality=85
    )

    return output.getvalue()


def get_image_preview(image_bytes):

    image = Image.open(
        io.BytesIO(image_bytes)
    )

    return image