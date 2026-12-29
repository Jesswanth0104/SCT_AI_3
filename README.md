# 📄 DocuMind AI

### AI-Powered Invoice Data Extraction and Validation

DocuMind AI is an intelligent document processing application that uses Google's Gemini AI to extract structured information from invoice images, validate extracted data, and identify potential inconsistencies.

Upload an invoice image and let AI turn unstructured document content into structured, machine-readable JSON.

## ✨ Features

- **AI-Powered Extraction:** Extract invoice details using Google Gemini.
- **Structured Output:** Convert invoice information into validated JSON using Pydantic.
- **Confidence Analysis:** Identify fields that may need manual review.
- **Image Quality Checks:** Basic heuristic checks for blank, blurry, or invalid images.
- **Financial Validation:** Compare extracted line-item totals, subtotal, tax, and grand total to flag discrepancies.
- **Interactive Dashboard:** Explore extracted invoice information through a Streamlit interface.
- **JSON Export:** Download the extracted invoice data.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application |
| Google Gemini API | AI-powered invoice extraction |
| Streamlit | Interactive web interface |
| Pydantic | Data validation |
| Pillow | Image processing |
| python-dotenv | Environment configuration |

## ⚙️ How It Works

1. Upload an invoice image (JPG, JPEG, or PNG).
2. The application checks the image's basic quality.
3. Gemini AI extracts invoice information.
4. Pydantic validates the extracted structure.
5. The application checks confidence indicators and financial consistency.
6. Review the results and download the JSON output.

## 📂 Project Structure

```text
DocuMind-AI/
│
├── app.py
├── config.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── models/
│   └── schema.py
│
├── services/
│   ├── vision.py
│   ├── extraction.py
│   └── validation.py
│
├── outputs/
│   └── invoice_result.json
│
├── uploads/
│
├── test_schema.py
├── test_extraction.py
├── test_pipeline.py
├── test_validation.py
└── test_bad_images.py
```

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd DocuMind-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never upload your actual `.env` file or API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 🧪 Testing

The project includes tests for:

- Invoice schema validation
- AI extraction
- End-to-end extraction pipeline
- Image quality validation
- Blank and blurry image handling

Run an individual test with:

```bash
python test_schema.py
```

Repeat with the other test files as needed.

## ⚠️ Current Limitations

- Currently designed for invoice image extraction.
- Image quality checks use basic heuristics.
- AI-generated confidence scores are indicators and are not calibrated probabilities.
- Extracted information should be reviewed before being used for financial or business decisions.
- Extraction quality depends on image clarity and AI model output.

## 👩‍💻 Developer

**DocuMind AI**

Built as part of the SkillCraft learning journey.

---

*Turning invoice images into structured data with AI.*