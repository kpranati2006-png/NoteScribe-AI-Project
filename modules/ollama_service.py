import ollama
import base64
import time
import os
import streamlit as st

from config import OLLAMA_MODEL, OLLAMA_HOST

# Local Ollama client
ollama_client = ollama.Client(
    host=OLLAMA_HOST,
    timeout=300
)


def get_gemini_key():
    """Get Gemini API key from Streamlit Secrets or environment."""

    try:
        return st.secrets.get("GEMINI_API_KEY", None)
    except Exception:
        return os.getenv("GEMINI_API_KEY")


def is_cloud_mode():
    """Check whether Gemini should be used."""

    return bool(get_gemini_key())


def check_ollama():
    """
    In cloud mode, verify Gemini configuration.
    Locally, verify Ollama connection.
    """

    if is_cloud_mode():
        return True, ["Gemini API configured successfully"]

    try:
        models = ollama_client.list()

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

        # --------------------------------
        # CLOUD MODE - GEMINI
        # --------------------------------

        api_key = get_gemini_key()

        if api_key:

            from google import genai
            from google.genai import types

            client = genai.Client(
                api_key=api_key
            )

            image_part = types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/jpeg"
            )

            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[
                    prompt,
                    image_part
                ]
            )

            if not response.text:
                raise Exception(
                    "Gemini returned an empty response."
                )

            elapsed_time = round(
                time.time() - start_time, 2
            )

            print(
                f"Gemini conversion completed in {elapsed_time} seconds"
            )

            return response.text

        # --------------------------------
        # LOCAL MODE - OLLAMA
        # --------------------------------

        encoded_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        response = ollama_client.chat(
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
            f"Ollama conversion completed in {elapsed_time} seconds"
        )

        return response.message.content

    except Exception as e:

        raise Exception(
            f"AI processing failed: {str(e)}"
        )