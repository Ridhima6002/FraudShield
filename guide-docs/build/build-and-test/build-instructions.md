# Build Instructions

## Prerequisites
- **Build Tool**: Python Environment (venv, conda, etc.)
- **Dependencies**: Listed in `requirements.txt` (FastAPI, uvicorn, pydantic, google-generativeai, pytest, python-dotenv, streamlit, requests)
- **Environment Variables**:
  - `GEMINI_API_KEY`: API Key for Google Generative AI (Gemini 3.1 Pro)
- **System Requirements**: OS independent, 512MB RAM, negligible disk space

## Build Steps

### 1. Configure Environment
```powershell
# Create a virtual environment (Recommended)
python -m venv .venv

# Activate the virtual environment (Windows)
.venv\Scripts\activate

# Copy env template
cp .env.example .env
# Edit .env and insert your real GEMINI_API_KEY
```

### 2. Install Dependencies
```bash
python -m pip install -r requirements.txt
```

### 3. Verify Build Success
- **Expected Output**: Successful installation messages from pip for all dependencies. No missing dependency warnings.
- **Build Artifacts**: `fraudshield.db` will be dynamically built inside the project root when the application runs for the first time.
- **Common Warnings**: `pip` version warnings are acceptable.

## Troubleshooting

### Build Fails with Dependency Errors
- **Cause**: Incompatible Python version (requires >= 3.9) or missing `pip`.
- **Solution**: Install Python from Python.org, ensure "Add Python to PATH" is checked during installation.

### Build Fails with Compilation Errors
- **Cause**: Missing C++ build tools for specific packages on Windows (rare for these specific dependencies).
- **Solution**: Install Microsoft Visual C++ Build Tools.
