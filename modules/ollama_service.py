import ollama
import base64
import time

from config import OLLAMA_MODEL, OLLAMA_HOST

client = ollama.Client(
    host=OLLAMA_HOST,
    timeout=300
)


def check_ollama():
    try:
        models = client.list()

        available_models = [
            model.model for model in models.models
        ]

        model_available = any(
            name.split(":")[0] == OLLAMA_MODEL.split(":")[0]
            for name in available_models
        )

        return model_available, available_models

    except Exception as e:
        return False, str(e)


def extract_notes(image_bytes):

    start_time = time.time()

    encoded_image = base64.b64encode(
        image_bytes
    ).decode("utf-8")

    prompt = """
    Extract the handwritten text from this image.

    Requirements:
    1. Preserve all readable content.
    2. Create a suitable title.
    3. Organise using Markdown headings.
    4. Use bullet points where appropriate.
    5. Preserve definitions and formulas.
    6. Correct obvious spelling mistakes.
    7. Do not invent information.
    8. Mark unreadable words as [Unclear].

    Return only the extracted notes in Markdown.
    """

    try:

        response = client.chat(
            model=OLLAMA_MODEL,

            messages=[
                {
                    "role": "user",
                    "content": prompt,
                    "images": [encoded_image]
                }
            ],

            options={
                "temperature": 0,
                "num_predict": 1024,
                "num_ctx": 4096
            },

            keep_alive="10m"
        )

        elapsed_time = round(
            time.time() - start_time, 2
        )

        print(
            f"Image conversion completed in {elapsed_time} seconds"
        )

        return response.message.content

    except Exception as e:

        raise Exception(
            f"Ollama processing failed: {str(e)}"
        )