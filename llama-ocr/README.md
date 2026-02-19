# Photo to Electronic Document Converter

This Streamlit app converts each photographed document into a clean electronic document using `llama3.2-vision` through Ollama.

## Features

- Upload one or multiple document photos.
- Extract text from every photo.
- Keep structure in Markdown format (titles, lists, and readable sections).
- Download one merged electronic document as a `.md` file.

## Installation and setup

1. **Install Ollama**

   ```bash
   curl -fsSL https://ollama.com/install.sh | sh
   ollama run llama3.2-vision
   ```

2. **Install dependencies**

   ```bash
   pip install streamlit ollama pillow
   ```

3. **Run the app**

   ```bash
   streamlit run app.py
   ```

## Notes

- OCR quality depends on image quality (lighting, blur, and resolution).
- For best results, use straight and high-resolution photos.
