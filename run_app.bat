@echo off
setlocal
cd /d "%~dp0"

echo ==============================================
echo RAG APP LAUNCHER
echo ==============================================

echo.
echo Setting up Virtual Environment...
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
)

echo Activating virtual environment...
call venv\Scripts\activate.bat

echo Installing requirements...
python -m pip install --upgrade pip
python -m pip install -r requirements-lock.txt --retries 3

echo.
echo Verifying environment:
python -c "import sys; print('Python executable:', sys.executable)"
python -c "import pydantic; print('Pydantic version:', pydantic.__version__)"
python -c "import chromadb; print('ChromaDB version:', chromadb.__version__)"
python -c "from langchain_chroma import Chroma; print('SUCCESS: langchain_chroma import works')"
python -c "from langchain_google_genai import ChatGoogleGenerativeAI; print('SUCCESS: langchain_google_genai import works')"

echo.
echo Starting Streamlit...
python -m streamlit run app.py --server.port=8501 --server.address=0.0.0.0

endlocal
pause
