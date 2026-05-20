from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import PlainTextResponse, HTMLResponse
from google import genai
from google.genai import types
import re

app = FastAPI(title="LaTeXify V2 - AI Document Converter")

try:
    client = genai.Client()
except Exception as e:
    print("Warning: Could not initialize Gemini Client. Did you set GEMINI_API_KEY?")

# 1. THE V2 FRONTEND (SEO Optimized & Production Ready)
HTML_PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    
    <title>Free Image & PDF to LaTeX Converter | LaTeXify</title>
    <meta name="title" content="Free Image & PDF to LaTeX Converter | LaTeXify">
    <meta name="description" content="Instantly convert complex math equations, multi-page PDF documents, and images into clean, compilable LaTeX code for free using AI.">
    <meta name="keywords" content="image to latex, pdf to latex, mathpix free alternative, convert math to code, latex equation generator, extract tikz from pdf, chemistry equation to latex, overleaf converter">
    <meta name="author" content="LaTeXify">

    <style>
        :root { --primary: #4F46E5; --primary-hover: #4338CA; --bg: #F3F4F6; --text: #1F2937; --card: #FFFFFF; }
        body { font-family: 'Inter', system-ui, sans-serif; background-color: var(--bg); color: var(--text); margin: 0; padding: 2rem; display: flex; flex-direction: column; min-height: 100vh;}
        
        .header { text-align: center; margin-bottom: 2rem; }
        h1 { margin-top: 0; font-size: 2.5rem; color: #111827; letter-spacing: -0.025em; }
        
        .workspace { display: grid; grid-template-columns: 1fr 1fr; gap: 2rem; max-width: 1400px; margin: 0 auto; width: 100%;}
        @media (max-width: 900px) { .workspace { grid-template-columns: 1fr; } }
        
        .panel { background: var(--card); padding: 2rem; border-radius: 12px; box-shadow: 0 10px 15px -3px rgba(0,0,0,0.1); display: flex; flex-direction: column;}
        .panel-title { font-weight: 600; margin-top: 0; margin-bottom: 1rem; color: #374151; font-size: 1.2rem;}
        
        .upload-area { border: 2px dashed #D1D5DB; border-radius: 8px; padding: 2rem; text-align: center; background-color: #F9FAFB; transition: all 0.2s; cursor: pointer;}
        .upload-area:hover { border-color: var(--primary); background-color: #EEF2FF; }
        
        #previewContainer { margin-top: 1rem; flex-grow: 1; display: none; border: 1px solid #E5E7EB; border-radius: 8px; overflow: hidden; background: #F9FAFB; }
        #previewFrame { width: 100%; height: 500px; border: none; object-fit: contain; }
        
        .controls { display: flex; gap: 1rem; margin-top: 1rem; flex-wrap: wrap;}
        button { background-color: var(--primary); color: white; border: none; padding: 0.75rem 1rem; border-radius: 6px; font-weight: 600; cursor: pointer; flex: 1; transition: background 0.2s; min-width: 140px;}
        button:hover { background-color: var(--primary-hover); }
        button:disabled { background-color: #9CA3AF; cursor: not-allowed; }
        .btn-secondary { background-color: #10B981; }
        .btn-secondary:hover { background-color: #059669; }
        
        .status-area { text-align: center; margin-top: 1rem; font-weight: 500; height: 24px;}
        .loading { color: var(--primary); animation: pulse 1.5s infinite; }
        @keyframes pulse { 0%, 100% { opacity: 1; } 50% { opacity: .5; } }
        
        textarea { width: 100%; box-sizing: border-box; flex-grow: 1; height: 500px; font-family: 'Fira Code', monospace; font-size: 0.9rem; background: #1E293B; color: #E2E8F0; padding: 1rem; border-radius: 8px; border: none; resize: none; line-height: 1.5; }
        
        .info-section { display: block; max-width: 1000px; margin: 3rem auto 0; width: 100%; }
        .info-card { background: var(--card); padding: 2rem; border-radius: 12px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.05); border: 1px solid #E5E7EB; margin-bottom: 2rem;}
        .info-card h2 { margin-top: 0; color: #111827; }
        .info-card h3 { margin-top: 1.5rem; color: #374151; font-size: 1.1rem;}
        .info-card p { color: #4B5563; line-height: 1.6;}
        .info-card code { background: #F3F4F6; padding: 0.2rem 0.4rem; border-radius: 4px; font-size: 0.85em; color: #DC2626;}
        
        footer { margin-top: auto; padding: 2rem 0 1rem; text-align: center; color: #6B7280; font-size: 0.9rem;}
        .social-links { margin-bottom: 0.5rem; }
        .social-links a { color: var(--primary); text-decoration: none; margin: 0 0.5rem; font-weight: 600;}
        .social-links a:hover { text-decoration: underline; }
    </style>
</head>
<body>
    <div class="header">
        <h1>LaTeXify</h1>
        <p>Free Image & PDF to LaTeX Converter</p>
    </div>

    <div class="workspace">
        <div class="panel">
            <h2 class="panel-title">1. Source Document</h2>
            <div class="upload-area" onclick="document.getElementById('fileInput').click()">
                Click to upload Image or PDF
                <input type="file" id="fileInput" accept="image/*, application/pdf" style="display: none;" onchange="handleFileSelect(event)">
            </div>
            
            <div id="previewContainer">
                <iframe id="previewFrame"></iframe>
            </div>

            <div class="controls">
                <button id="submitBtn" onclick="uploadFile()">Convert to LaTeX 🚀</button>
            </div>
            <div id="status" class="status-area"></div>
        </div>

        <div class="panel">
            <h2 class="panel-title">2. Generated Code</h2>
            <textarea id="outputBox" placeholder="Your compiled LaTeX code will appear here..." readonly></textarea>
            
            <div class="controls">
                <button onclick="copyCode()">Copy to Clipboard</button>
                <button class="btn-secondary" onclick="downloadTex()">Download .tex File</button>
            </div>
        </div>
    </div>

    <div class="info-section">
        <div class="info-card">
            <h2>Frequently Asked Questions</h2>
            
            <h3>Is this a free alternative to Mathpix?</h3>
            <p>Yes. LaTeXify was built to be a completely free, highly accurate alternative for students and researchers. It uses advanced Vision AI to extract text, math, and diagrams.</p>

            <h3>How do I convert a PDF to LaTeX?</h3>
            <p>Simply click the upload zone above and select your multi-page PDF. The AI will read the document, maintain your page margins, extract the text, and generate a fully compilable <code>.tex</code> file ready to be pasted into Overleaf.</p>

            <h3>Can it handle Chemistry equations and TikZ diagrams?</h3>
            <p>Absolutely. Unlike standard OCR tools, LaTeXify is configured to automatically write native <code>mhchem</code> code for chemical equations and natively recreate flowcharts and geometry using the <code>tikz</code> and <code>pgfplots</code> packages.</p>
            
            <h3>How accurate is the math extraction?</h3>
            <p>LaTeXify uses the Gemini 2.5 architecture, making it state-of-the-art at recognizing complex matrices, integrals, fractions, and algorithmic pseudocode (using <code>algorithm2e</code>).</p>
        </div>
    </div>

    <footer>
        <div class="social-links">
            <a href="#" target="https://github.com/Nanosph-coder">GitHub</a> | 
            <a href="#" target="https://www.linkedin.com/in/nayan-rawal-072366386/">LinkedIn</a>
        </div>
        <p>&copy; 2026 Built with FastAPI & Gemini AI</p>
    </footer>

    <script>
        let currentFileName = "document";

        function handleFileSelect(event) {
            const file = event.target.files[0];
            if (!file) return;
            
            currentFileName = file.name.replace(/\.[^/.]+$/, ""); 
            
            const previewUrl = URL.createObjectURL(file);
            const frame = document.getElementById('previewFrame');
            const container = document.getElementById('previewContainer');
            
            frame.src = previewUrl;
            container.style.display = "block";
            document.getElementById('outputBox').value = "";
            document.getElementById('status').textContent = "";
        }

        async function uploadFile() {
            const fileInput = document.getElementById('fileInput');
            const outputBox = document.getElementById('outputBox');
            const status = document.getElementById('status');
            const btn = document.getElementById('submitBtn');

            if (fileInput.files.length === 0) {
                status.textContent = "Please select a file first.";
                status.style.color = "red";
                return;
            }

            const formData = new FormData();
            formData.append("file", fileInput.files[0]);

            btn.disabled = true;
            status.textContent = "AI is writing your LaTeX code...";
            status.className = "status-area loading";
            outputBox.value = "";

            try {
                const response = await fetch('/convert', { method: 'POST', body: formData });
                if (!response.ok) throw new Error(await response.text());
                
                outputBox.value = await response.text();
                status.textContent = "Conversion Complete!";
                status.className = "status-area";
                status.style.color = "green";
            } catch (error) {
                status.textContent = "Error occurred. Check console or API limits.";
                status.style.color = "red";
            } finally {
                btn.disabled = false;
            }
        }

        function copyCode() {
            const codeBox = document.getElementById("outputBox");
            if(!codeBox.value) return;
            codeBox.select();
            document.execCommand("copy");
            alert("Code copied to clipboard!");
        }

        function downloadTex() {
            const text = document.getElementById("outputBox").value;
            if(!text) {
                alert("No code to download yet!");
                return;
            }
            
            const blob = new Blob([text], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            
            a.href = url;
            a.download = currentFileName + "_latexify.tex";
            document.body.appendChild(a);
            a.click();
            
            window.URL.revokeObjectURL(url);
            document.body.removeChild(a);
        }
    </script>
</body>
</html>
"""

@app.get("/", response_class=HTMLResponse)
async def serve_frontend():
    return HTML_PAGE

# 2. THE BACKEND (Using Gemini 2.5 Flash for Speed & Rate Limits)
@app.post("/convert", response_class=PlainTextResponse)
async def convert_file_to_latex(file: UploadFile = File(...)):
    if not (file.content_type.startswith("image/") or file.content_type == "application/pdf"):
        raise HTTPException(status_code=400, detail="Only images and PDF files are supported.")
        
    try:
        file_bytes = await file.read()
        document_part = types.Part.from_bytes(data=file_bytes, mime_type=file.content_type)
        
        system_instruction = (
            "You are an expert academic LaTeX typesetter. Convert images and PDFs into flawless LaTeX code.\n"
            "Rules:\n"
            "1. NEVER output conversational text.\n"
            "2. ALWAYS start with \\documentclass{article}.\n"
            "3. PREAMBLE MUST INCLUDE: \\usepackage{amsmath, amssymb, graphicx, geometry, booktabs, tikz, pgfplots, tcolorbox, mhchem, algorithm2e}\n"
            "4. CHEMISTRY: Use the \\ce{} command from mhchem for all chemical equations.\n"
            "5. COMPUTER SCIENCE: Use the algorithm2e environment for pseudocode and algorithms.\n"
            "6. LAYOUT & MARGINS: Use \\geometry to match visual margins. Use tcolorbox for boxed text.\n"
            "7. DIAGRAMS: Replicate geometric figures natively using tikz/pgfplots.\n"
            "8. Output the entire code block so it compiles instantly."
        )

        prompt = "Transcribe this document into a full LaTeX document following your system instructions."
        
        config = types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.1, 
        )
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[prompt, document_part],
            config=config
        )
        
        raw_text = response.text
        match = re.search(r'(\\documentclass.*?\\end\{document\})', raw_text, re.DOTALL)
        
        if match:
            clean_latex = match.group(1)
        else:
            clean_latex = raw_text.strip()
            if clean_latex.startswith("```latex"): 
                clean_latex = clean_latex[8:]
            elif clean_latex.startswith("```"): 
                clean_latex = clean_latex[3:]
            if clean_latex.endswith("```"): 
                clean_latex = clean_latex[:-3]
            clean_latex = clean_latex.strip()
            
        return clean_latex
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"API error: {str(e)}")
