# ✍️ NoteScribe AI
### Transform Handwritten Notes into Smart Digital Notes

NoteScribe AI is an AI-powered handwritten notes digitisation application that converts handwritten notes into structured, searchable and editable digital content using local Vision Language Models.

It uses **Ollama and Qwen2.5-VL** to recognise handwritten text, organise information and generate well-formatted Markdown notes.

The application is designed to make studying, organising and managing handwritten academic notes easier and more efficient.

---

## 🚀 Problem Statement

Students frequently maintain academic notes in handwritten formats. However, handwritten notes present several challenges:

- Difficult to search for specific topics or keywords.
- Time-consuming to convert into digital documents.
- Difficult to organise and maintain.
- Challenging to reuse or edit handwritten content.
- Managing multiple handwritten PDFs and images can become inconvenient.

NoteScribe AI addresses these problems by automating handwritten text recognition and digital note organisation.

---

## 💡 Proposed Solution

NoteScribe AI provides an intelligent platform that:

1. Accepts handwritten notes in image and PDF formats.
2. Processes uploaded images using image preprocessing techniques.
3. Uses a locally running AI vision model to recognise handwritten content.
4. Converts extracted content into structured Markdown.
5. Organises notes using headings, subheadings and bullet points.
6. Allows users to review and edit the extracted content.
7. Provides downloadable digital notes.
8. Maintains a history of previously converted notes.

---

## ✨ Key Features

### 1. Handwriting Recognition
- AI-powered handwriting recognition.
- Uses Qwen2.5-VL through Ollama.
- Extracts handwritten academic content.

### 2. Image and PDF Support
- Upload handwritten images.
- Upload PDF documents.
- Process PDF pages individually.

### 3. Intelligent Note Organisation
- Automatic title generation.
- Structured headings and subheadings.
- Bullet points and numbered lists.
- Improved text formatting.
- Preservation of technical terms and definitions.

### 4. Side-by-Side Preview
- View the original handwritten image.
- Compare it with extracted digital content.
- Edit recognised text before saving.

### 5. Download Options
- Export notes in Markdown format.
- Download extracted content as TXT files.

### 6. Note Management
- Save converted notes.
- Browse previously converted notes.
- Search saved notes.
- Open and edit existing notes.
- Delete unwanted notes.

### 7. Local AI Processing
- Uses Ollama for local model inference.
- Does not require uploading handwritten documents to a third-party AI API.
- Provides a locally controlled processing environment.

---

## 🛠️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit, HTML, CSS |
| AI Model | Qwen2.5-VL 3B |
| AI Runtime | Ollama |
| Image Processing | Pillow, OpenCV |
| PDF Processing | PyMuPDF |
| Database | SQLite |
| Output Format | Markdown, TXT |
| Development Environment | Visual Studio Code |

---

## 🏗️ System Architecture

The application follows a modular architecture.

```text
              USER
                |
                v
       Streamlit Web Interface
                |
                v
        File Upload Module
                |
          +-----+-----+
          |           |
          v           v
      Image File    PDF File
          |           |
          v           v
    Image Processor  PDF Processor
          |           |
          +-----+-----+
                |
                v
        Processed Images
                |
                v
          Ollama Runtime
                |
                v
          Qwen2.5-VL 3B
                |
                v
       Handwriting Recognition
                |
                v
        Markdown Generation
                |
          +-----+------+
          |            |
          v            v
      Text Editor   SQLite Database
          |            |
          v            v
     Download       Note History
     Markdown/TXT   and Search
```

---

## 📂 Project Structure

```text
handwritten-notes-converter/
│
├── app.py
├── config.py
├── database.py
├── requirements.txt
│
├── modules/
│   ├── __init__.py
│   ├── ollama_service.py
│   ├── image_processor.py
│   └── pdf_processor.py
│
├── assets/
│   └── style.css
│
├── uploads/
│
├── converted_notes/
│
├── database/
│
├── .gitignore
│
└── README.md
```

### Module Description

| File | Responsibility |
|---|---|
| `app.py` | Main application and user interface |
| `config.py` | Application configuration |
| `database.py` | SQLite database operations |
| `ollama_service.py` | Communication with the local AI model |
| `image_processor.py` | Image preprocessing |
| `pdf_processor.py` | PDF-to-image conversion |
| `style.css` | Custom application styling |

---

## ⚙️ Installation and Setup

### Prerequisites

Install the following software:

- Python 3.10 or above
- Visual Studio Code
- Git
- Ollama

Download Ollama:

https://ollama.com/download

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/NoteScribe-AI.git
```

Navigate into the project:

```bash
cd NoteScribe-AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Download the AI Model

Run:

```bash
ollama pull qwen2.5vl:3b
```

The model is used for handwritten image recognition.

### Step 5: Start Ollama

Make sure Ollama is running on your system.

If necessary, execute:

```bash
ollama serve
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser.

Default local address:

```text
http://localhost:8501
```

---

## 🔄 Application Workflow

1. The user uploads a handwritten image or PDF.
2. The application processes the uploaded document.
3. PDF documents are converted into individual page images.
4. Images are preprocessed to improve readability.
5. The processed images are sent to the locally running Qwen2.5-VL model.
6. The AI model extracts handwritten content.
7. Extracted content is organised into Markdown.
8. The user reviews and edits the generated notes.
9. The final notes can be downloaded or saved in the application database.

---

## 🔐 Privacy and Data Processing

NoteScribe AI uses a locally running Ollama model for AI inference.

- Handwritten documents are processed locally by default.
- No external AI API is required for the core recognition workflow.
- Uploaded files and generated notes are stored locally by the application.
- Users should avoid committing personal documents or database files to public repositories.

---

## ⚡ Performance Considerations

AI inference performance depends on:

- Hardware specifications.
- Image resolution and quality.
- Handwriting clarity.
- Number of pages.
- Available system memory.
- AI model size.

The application uses image resizing and page-by-page PDF processing to manage resource consumption.

---

## 🔮 Future Enhancements

Planned improvements include:

- Faster handwriting recognition.
- Improved recognition of complex handwriting.
- Multi-language handwriting support.
- Mathematical equation recognition.
- Export to PDF and DOCX.
- Advanced search across converted notes.
- Automatic subject-wise note classification.
- Cloud deployment.
- User authentication and personalised note libraries.

---

## 🎯 Project Objective

The primary objective of NoteScribe AI is to bridge the gap between traditional handwritten academic notes and modern digital learning environments through locally powered artificial intelligence.

---

## 👩‍💻 Developed With

**Python | Streamlit | Ollama | Qwen2.5-VL | OpenCV | SQLite**

*Turning handwritten knowledge into organised digital learning.*

---

## 📄 License

This project is developed for educational and academic purposes.
