# RAG Project Installation Guide

This guide ensures a clean, conflict-free installation of the RAG (Retrieval-Augmented Generation) project, specifically resolving previous incompatibilities between `pydantic` and `langchain`.

## Known Compatibility Constraints

1. **Pydantic & LangChain**: LangChain 0.3.x requires Pydantic 2.x and has specific expectations of `pydantic-core` versions. The `generic_origin` error occurs when the `pydantic-core` version drifts from the expected one for the pydantic build, or when a newer Langchain core expects a different Pydantic schema validation signature. Here we pin exactly to `pydantic==2.10.6` and `pydantic-core==2.27.2`.
2. **LangSmith**: Unpinned `langsmith` versions can cause conflicts with pinned `langchain-core` versions. This installation pins all core ecosystem tools to stable variants.
3. **ChromaDB**: Native embeddings required by `langchain-chroma==0.2.2` are tested optimally against `chromadb==0.6.3`. Upgrading beyond this can break connection handlers in Windows.

## Installation Instructions

We strongly recommend using a dedicated virtual environment layout.

### 1. Create and Activate Virtual Environment
```bash
python -m venv venv

# Windows
.\venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 2. Install Exact Dependencies
Do not use `pip install langchain`. Always use the locked requirements file to prevent version drift.

```bash
pip install --no-cache-dir -r requirements-lock.txt
```

### 3. Verify Compatibility
```bash
pip check
```
It should return `No broken requirements found.`

Run the app via:
```bash
python -m streamlit run app.py
```
