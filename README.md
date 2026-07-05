# 🚀 LaTeXify V2 - AI Document to LaTeX Converter

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54)](https://www.python.org/)
[![Gemini API](https://img.shields.io/badge/Gemini%20API-8E75B2?style=for-the-badge&logo=google&logoColor=white)](https://aistudio.google.com/)

LaTeXify is a powerful, open-source web application that uses Google's **Gemini 2.5 Flash Vision API** to instantly convert multi-page PDFs and images of math, text, and diagrams into clean, fully compilable LaTeX code. 

Built as a free alternative to paid OCR tools like Mathpix, LaTeXify goes a step further by natively supporting chemistry equations, pseudocode, and recreating diagrams using TikZ.

## ✨ Features

- **Dual-Pane Interface:** Preview your uploaded document side-by-side with the generated code.
- **Multi-Page PDF Support:** Drop in an entire homework assignment or research paper; the AI processes every page.
- **Advanced Academic Packages:** Natively supports and writes code for:
  - `amsmath` & `amssymb` (Complex Mathematics)
  - `mhchem` (Chemistry Equations)
  - `algorithm2e` (Computer Science Pseudocode)
  - `tikz` & `pgfplots` (Native Diagram & Graph replication)
  - `tcolorbox` & `geometry` (Layout and visual margin matching)
- **Instant Export:** 1-click "Copy to Clipboard" or Download as a `.tex` file for Overleaf.

---

## 🛠️ Tech Stack

- **Backend:** Python, FastAPI, Uvicorn
- **AI Engine:** Google GenAI SDK (`gemini-2.5-flash`)
- **Frontend:** HTML5, Vanilla JavaScript, CSS3 (No external frameworks required)

---

## 🚀 Local Setup & Installation

Follow these steps to run the application on your local machine.

### 1. Clone the repository
```bash
git clone [https://github.com/your-username/latexify-app.git](https://github.com/your-username/latexify-app.git)
cd latexify-app

```

### 2. Create a Virtual Environment (Recommended)

This is especially important for Debian/Kali Linux users to avoid system package conflicts.

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

*(If you don't have a `requirements.txt`, run: `pip install fastapi uvicorn google-genai python-multipart`)*

### 4. Set your Gemini API Key

You can get a free API key from [Google AI Studio](https://aistudio.google.com/).

```bash
export GEMINI_API_KEY="your_api_key_here"

```

*(On Windows PowerShell, use: `$env:GEMINI_API_KEY="your_api_key_here"`)*

### 5. Start the Server

```bash
uvicorn main:app --reload

```

Open your browser and navigate to **`http://127.0.0.1:8000/`**.

---

## 🌐 Deploying to the Web (Free)

The easiest way to host this app for free is using **Render.com**.

1. Push this repository to your GitHub.
2. Go to [Render](https://render.com/), click **New +**, and select **Web Service**.
3. Connect your GitHub repository.
4. Set the build and start commands:
* **Build Command:** `pip install -r requirements.txt`
* **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`


5. Go to **Environment Variables** and add your `GEMINI_API_KEY`.
6. Click **Deploy**.

---

## 💡 How to Use

1. **Upload:** Click the drag-and-drop zone to select a PDF or Image file.
2. **Preview:** Verify the document in the left panel.
3. **Generate:** Click **"Convert to LaTeX 🚀"**. The AI will analyze the layout, text, and math.
4. **Compile:** Copy the generated code or download the `.tex` file and paste it directly into Overleaf or your local TeX editor.

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!
Feel free to check the [issues page](https://www.google.com/search?q=https://github.com/your-username/latexify-app/issues).

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

Distributed under the MIT License. See `LICENSE` for more information.

```

```
