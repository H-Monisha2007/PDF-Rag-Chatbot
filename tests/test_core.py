import pytest
import os
from unittest.mock import MagicMock, patch
from langchain_core.documents import Document
import config
from text_chunker import chunk_documents
from utils import calculate_file_hash, sanitize_filename

def test_sanitize_filename():
    assert sanitize_filename("hacker/path/traversal.pdf") == "traversal.pdf"
    assert sanitize_filename("file name with spaces.docx") == "file_name_with_spaces.docx"
    assert sanitize_filename("../../../etc/passwd") == "passwd"

def test_chunking():
    doc = Document(page_content="This is a long document that needs to be split into multiple chunks for embedding.", metadata={"file_name": "test.txt", "file_hash": "hash123"})
    # Override config for small chunks in test
    with patch("config.CHUNK_SIZE", 20), patch("config.CHUNK_OVERLAP", 0):
        chunks = chunk_documents([doc])
        assert len(chunks) > 1
        assert "chunk_id" in chunks[0].metadata

@patch("embeddings.GeminiEmbeddingsManager.embed_documents")
def test_embedding_manager_mock(mock_embed):
    from embeddings import get_embedding_manager
    mock_embed.return_value = [[0.1, 0.2, 0.3]]
    mgr = get_embedding_manager()
    res = mgr.embed_documents(["test text"])
    assert len(res) == 1
    assert res[0] == [0.1, 0.2, 0.3]

def test_file_hashing(tmp_path):
    d = tmp_path / "subdir"
    d.mkdir()
    p = d / "hello.txt"
    p.write_text("content")
    
    hash1 = calculate_file_hash(str(p))
    hash2 = calculate_file_hash(str(p))
    
    p.write_text("modified content")
    hash3 = calculate_file_hash(str(p))
    
    assert hash1 == hash2
    assert hash1 != hash3

@pytest.mark.skipif(not config.GOOGLE_API_KEY, reason="API Key not found")
def test_real_embedding_availability():
    from embeddings import get_embedding_model
    model = get_embedding_model()
    res = model.embed_query("is the model working?")
    assert len(res) > 0
