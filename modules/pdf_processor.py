import fitz
import io

from PIL import Image

from modules.image_processor import process_image


def pdf_to_images(pdf_bytes):

    document = fitz.open(
        stream=pdf_bytes,
        filetype="pdf"
    )

    images = []

    for page_number in range(len(document)):

        page = document.load_page(page_number)

        # Render page at moderate resolution
        pix = page.get_pixmap(
            matrix=fitz.Matrix(1.5, 1.5),
            alpha=False
        )

        image_bytes = pix.tobytes("png")

        # Optimise image
        processed_image = process_image(
            image_bytes
        )

        images.append({
            "page": page_number + 1,
            "image": processed_image
        })

    document.close()

    return images