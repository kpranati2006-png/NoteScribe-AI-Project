import streamlit as st

import os
import re
import io
import base64
import zipfile
import html

from config import APP_NAME, APP_TAGLINE, OLLAMA_MODEL

from modules.ollama_service import (
    extract_notes,
    check_ollama
)

from modules.image_processor import (
    process_image,
    get_image_preview
)

from modules.pdf_processor import (
    pdf_to_images
)

from database import (
    initialize_database,
    save_note,
    get_all_notes,
    delete_note
)


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(

    page_title="NoteScribe AI",

    page_icon="✦",

    layout="wide",

    initial_sidebar_state="expanded"

)


# --------------------------------------------------
# LOAD CSS
# --------------------------------------------------

def load_css():

    with open("assets/style.css", "r", encoding="utf-8") as file:

        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


load_css()


# --------------------------------------------------
# DATABASE
# --------------------------------------------------

initialize_database()


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "page" not in st.session_state:

    st.session_state.page = "Dashboard"


if "converted_content" not in st.session_state:

    st.session_state.converted_content = ""


if "original_image" not in st.session_state:

    st.session_state.original_image = None


if "current_filename" not in st.session_state:

    st.session_state.current_filename = ""


if "current_page_results" not in st.session_state:

    st.session_state.current_page_results = []


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def extract_title(content):

    for line in content.split("\n"):

        if line.startswith("# "):

            return line.replace("# ", "").strip()

    return "Untitled Notes"


def get_total_notes():

    return len(get_all_notes())


def create_markdown(content):

    return content.encode("utf-8")


def show_message(message, kind="info", container=None):

    """Render a readable themed message without changing application logic."""

    allowed_kinds = {"success", "info", "warning", "error", "processing"}

    if kind not in allowed_kinds:
        kind = "info"

    target = container if container is not None else st
    safe_message = html.escape(str(message))

    target.markdown(
        f'<div class="app-message {kind}">{safe_message}</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown(
        """
        <h1 style='color:#6957D5; font-size:27px;'>
            ✦ NoteScribe
        </h1>
        <p style='color:#888; margin-top:-15px;'>
            AI Notes Workspace
        </p>
        """,

        unsafe_allow_html=True
    )

    st.divider()

    st.markdown("##### WORKSPACE")

    if st.button(
        "▣  Dashboard",
        use_container_width=True
    ):

        st.session_state.page = "Dashboard"

    if st.button(
        "✧  Convert Notes",
        use_container_width=True
    ):

        st.session_state.page = "Convert Notes"

    if st.button(
        "▤  My Notes",
        use_container_width=True
    ):

        st.session_state.page = "My Notes"

    st.divider()

    st.markdown("##### PREFERENCES")

    if st.button(
        "⚙  Settings",
        use_container_width=True
    ):

        st.session_state.page = "Settings"

    st.markdown("---")

    st.markdown(
        """
        <div style='background:#F2EFFF;
                    padding:15px;
                    border-radius:12px;'>

        <b style='color:#6957D5;'>✦ Powered by Ollama</b>

        <p style='font-size:12px;color:#777;'>
        Your notes are processed locally
        using AI.
        </p>

        </div>
        """,

        unsafe_allow_html=True
    )


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if st.session_state.page == "Dashboard":

    st.markdown(
        f"""
        <div class="hero">

        <h1>Welcome to NoteScribe AI ✦</h1>

        <p>{APP_TAGLINE}</p>

        <p>
        Transform handwritten class notes into
        structured digital documents.
        </p>

        </div>
        """,

        unsafe_allow_html=True
    )

    notes = get_all_notes()

    total_notes = len(notes)

    total_pages = sum(
        len(note[2].split(","))
        for note in notes
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-label">
            Total Notes
            </div>

            <div class="metric-value">
            {total_notes}
            </div>

            </div>
            """,

            unsafe_allow_html=True
        )

    with col2:

        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-label">
            AI Model
            </div>

            <div class="metric-value"
                 style="font-size:20px;">
            Qwen 3B
            </div>

            </div>
            """,

            unsafe_allow_html=True
        )

    with col3:

        st.markdown(
            f"""
            <div class="metric-card">

            <div class="metric-label">
            Processing Mode
            </div>

            <div class="metric-value"
                 style="font-size:20px;">
            Local AI
            </div>

            </div>
            """,

            unsafe_allow_html=True
        )

    st.markdown(
        '<div class="section-title">Start Converting</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        Upload your handwritten notes and let AI
        organise them into beautiful digital documents.
        """
    )

    if st.button(
        "✧ Start Converting Notes",
        use_container_width=False
    ):

        st.session_state.page = "Convert Notes"

        st.rerun()

    st.markdown("---")

    st.markdown(
        '<div class="section-title">Recently Converted</div>',
        unsafe_allow_html=True
    )

    if notes:

        for note in notes[:4]:

            with st.container(border=True):

                col1, col2 = st.columns([4, 1])

                with col1:

                    st.markdown(f"**{note[1]}**")

                    st.caption(
                        f"File: {note[2]} | {note[4]}"
                    )

                with col2:

                    if st.button(
                        "Open",
                        key=f"open_{note[0]}"
                    ):

                        st.session_state.converted_content = note[3]

                        st.session_state.page = "My Notes"

                        st.rerun()

    else:

        show_message(
            "No notes converted yet. Upload your first notes to get started!",
            "info"
        )


# --------------------------------------------------
# CONVERT NOTES
# --------------------------------------------------

elif st.session_state.page == "Convert Notes":

    st.title("✧ Convert Your Notes")

    st.caption(
        "Upload handwritten images or PDF documents."
    )

    st.markdown("---")

    uploaded_files = st.file_uploader(

        "Upload your handwritten notes",

        type=["png", "jpg", "jpeg", "pdf"],

        accept_multiple_files=True,

        help="Upload images or PDF documents."
    )

    st.markdown(
        f"""
        <span class="badge">
        AI Model: {OLLAMA_MODEL}
        </span>
        """,

        unsafe_allow_html=True
    )

    if uploaded_files:

        show_message(
            f"{len(uploaded_files)} file(s) uploaded successfully.",
            "success"
        )

        for file in uploaded_files:

            st.write("📄", file.name)

    if st.button(
        "✧ Convert to Digital Notes",
        use_container_width=True
    ):

        if not uploaded_files:

            show_message(
                "Please upload at least one image or PDF.",
                "warning"
            )

        else:

            is_available, model_info = check_ollama()

            if not is_available:

                show_message(
                    "Ollama model not available. Check that Ollama is running and qwen2.5vl:3b is installed.",
                    "error"
                )

                st.code(str(model_info))

            else:

                all_results = []

                progress = st.progress(0)

                status = st.empty()

                total_files = len(uploaded_files)

                processed_count = 0

                try:

                    for uploaded_file in uploaded_files:

                        file_bytes = uploaded_file.getvalue()

                        if uploaded_file.name.lower().endswith(".pdf"):

                            pages = pdf_to_images(
                                file_bytes
                            )

                        else:

                            processed_image = process_image(
                                file_bytes
                            )

                            pages = [
                                {
                                    "page": 1,
                                    "image": processed_image
                                }
                            ]

                        for page_data in pages:

                            page_number = page_data["page"]

                            show_message(
                                f"Processing {uploaded_file.name} - Page {page_number}",
                                "processing",
                                container=status
                            )

                            extracted_text = extract_notes(
                                page_data["image"]
                            )

                            all_results.append({

                                "filename": uploaded_file.name,

                                "page": page_number,

                                "image": page_data["image"],

                                "content": extracted_text

                            })

                        processed_count += 1

                        progress.progress(
                            processed_count / total_files
                        )

                    st.session_state.current_page_results = all_results

                    combined_content = ""

                    for result in all_results:

                        combined_content += (

                            f"\n\n# {result['filename']} "
                            f"- Page {result['page']}\n\n"

                            + result["content"]

                        )

                    st.session_state.converted_content = combined_content

                    st.session_state.original_image = all_results[0]["image"]

                    st.session_state.current_filename = uploaded_files[0].name

                    show_message(
                        "Notes converted successfully!",
                        "success",
                        container=status
                    )

                    st.balloons()

                except Exception as e:

                    show_message(
                        f"Conversion failed: {str(e)}",
                        "error"
                    )

    # ----------------------------------------------
    # CONVERSION RESULT
    # ----------------------------------------------

    if st.session_state.current_page_results:

        st.markdown("---")

        st.markdown(
            '<div class="section-title">Conversion Results</div>',
            unsafe_allow_html=True
        )

        results = st.session_state.current_page_results

        selected_page = st.selectbox(

            "Select page to preview",

            range(len(results)),

            format_func=lambda x:
            f"{results[x]['filename']} - Page {results[x]['page']}"

        )

        result = results[selected_page]

        left, right = st.columns(2)

        with left:

            st.markdown("### Original Notes")

            image = get_image_preview(
                result["image"]
            )

            st.image(
                image,
                use_container_width=True
            )

        with right:

            st.markdown("### Digital Notes")

            edited_text = st.text_area(

                "Edit your extracted notes",

                value=result["content"],

                height=450,

                key=f"editor_{selected_page}"

            )

            result["content"] = edited_text

        # Rebuild combined content after editing

        st.session_state.converted_content = "\n\n".join(

            f"# {r['filename']} - Page {r['page']}\n\n{r['content']}"

            for r in results

        )

        st.markdown("---")

        st.markdown("### Export Your Notes")

        col1, col2, col3 = st.columns(3)

        with col1:

            st.download_button(

                "⬇ Download Markdown",

                data=create_markdown(
                    st.session_state.converted_content
                ),

                file_name="notes.md",

                mime="text/markdown",

                use_container_width=True

            )

        with col2:

            st.download_button(

                "⬇ Download TXT",

                data=st.session_state.converted_content,

                file_name="notes.txt",

                mime="text/plain",

                use_container_width=True

            )

        with col3:

            if st.button(
                "Save to My Notes",
                use_container_width=True
            ):

                title = extract_title(
                    st.session_state.converted_content
                )

                filenames = ", ".join(
                    dict.fromkeys(
                        r["filename"] for r in results
                    )
                )

                save_note(

                    title,

                    filenames,

                    st.session_state.converted_content

                )

                show_message(
                    "Notes saved successfully!",
                    "success"
                )


# --------------------------------------------------
# MY NOTES
# --------------------------------------------------

elif st.session_state.page == "My Notes":

    st.title("▤ My Notes")

    st.caption(
        "Access your previously converted documents."
    )

    notes = get_all_notes()

    search = st.text_input(
        "Search your notes",
        placeholder="Search by title..."
    )

    filtered_notes = [

        note for note in notes

        if search.lower() in note[1].lower()

    ]

    if not filtered_notes:

        show_message("No matching notes found.", "info")

    for note in filtered_notes:

        with st.container(border=True):

            col1, col2 = st.columns([5, 1])

            with col1:

                st.subheader(note[1])

                st.caption(
                    f"{note[2]} | {note[4]}"
                )

            with col2:

                if st.button(
                    "Open",
                    key=f"view_{note[0]}"
                ):

                    st.session_state.converted_content = note[3]

                    st.session_state.page = "View Note"

                    st.rerun()

                if st.button(
                    "Delete",
                    key=f"delete_{note[0]}"
                ):

                    delete_note(note[0])

                    st.rerun()


# --------------------------------------------------
# VIEW SAVED NOTE
# --------------------------------------------------

elif st.session_state.page == "View Note":

    st.title("Digital Notes")

    edited_content = st.text_area(

        "Edit your notes",

        value=st.session_state.converted_content,

        height=500

    )

    st.session_state.converted_content = edited_content

    st.download_button(

        "Download Markdown",

        data=edited_content,

        file_name="notes.md",

        mime="text/markdown"

    )

    if st.button("Back to My Notes"):

        st.session_state.page = "My Notes"

        st.rerun()


# --------------------------------------------------
# SETTINGS
# --------------------------------------------------

elif st.session_state.page == "Settings":

    st.title("⚙ Settings")

    st.subheader("AI Configuration")

    st.write(
        "Current AI Model:",
        OLLAMA_MODEL
    )

    available, models = check_ollama()

    if available:

        show_message("Ollama is connected successfully.", "success")

    else:

        show_message("Ollama connection or model verification failed.", "error")

        st.code(str(models))

    st.markdown("---")

    st.subheader("Application Information")

    st.write("Application: NoteScribe AI")

    st.write("Version: 1.0.0")

    st.write("AI Engine: Ollama")

    st.write("Vision Model: Qwen2.5-VL 3B")

    st.write("Processing: Local")

    st.markdown("---")

    show_message(
        "Your uploaded notes are processed locally through your Ollama installation.",
        "info"
    )