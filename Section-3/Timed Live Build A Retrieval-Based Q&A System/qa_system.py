from pathlib import Path
from typing import Dict, List, Optional
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class DocumentQASystem:
    """Retrieval-based Q&A using TF-IDF and cosine similarity."""

    def __init__(self, data_dir: Path, chunk_size: int = 90,
                 overlap: int = 20, relevance_threshold: float = 0.05):
        if chunk_size <= 0:
            raise ValueError("chunk_size must be positive")
        if overlap < 0 or overlap >= chunk_size:
            raise ValueError("overlap must be >= 0 and smaller than chunk_size")
        self.data_dir = Path(data_dir)
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.relevance_threshold = relevance_threshold
        self.documents: List[Dict[str, str]] = []
        self.chunks: List[Dict[str, str]] = []
        self.vectorizer: Optional[TfidfVectorizer] = None
        self.document_matrix = None

    def load_documents(self) -> None:
        if not self.data_dir.exists():
            raise FileNotFoundError(f"Data folder not found: {self.data_dir}")
        paths = sorted(self.data_dir.glob("*.txt"))
        if not paths:
            raise FileNotFoundError("No .txt documents found in the data folder.")
        self.documents = []
        for path in paths:
            text = path.read_text(encoding="utf-8").strip()
            if text:
                self.documents.append({"source": path.name, "text": text})
        if not self.documents:
            raise ValueError("All .txt documents are empty.")
        print(f"Loaded {len(self.documents)} document(s).")

    def _split_into_chunks(self, text: str) -> List[str]:
        words = text.split()
        chunks = []
        step = self.chunk_size - self.overlap
        for start in range(0, len(words), step):
            chunk = words[start:start + self.chunk_size]
            if chunk:
                chunks.append(" ".join(chunk))
            if start + self.chunk_size >= len(words):
                break
        return chunks

    def build_index(self) -> None:
        if not self.documents:
            raise ValueError("Call load_documents() before build_index().")
        self.chunks = []
        for doc in self.documents:
            for number, text in enumerate(self._split_into_chunks(doc["text"]), 1):
                self.chunks.append({
                    "text": text, "source": doc["source"], "chunk_id": str(number)
                })
        if not self.chunks:
            raise ValueError("No chunks were created.")
        self.vectorizer = TfidfVectorizer(stop_words="english")
        self.document_matrix = self.vectorizer.fit_transform(
            [chunk["text"] for chunk in self.chunks]
        )
        print(f"Created {len(self.chunks)} chunks "
              f"(size={self.chunk_size}, overlap={self.overlap}).")
        print("TF-IDF retrieval index is ready.")

    def ask(self, question: str) -> Dict[str, object]:
        if self.vectorizer is None or self.document_matrix is None:
            raise RuntimeError("Build the index before asking questions.")
        question = question.strip()
        if not question:
            return {"answer": "Please enter a question.", "matched": False,
                    "source": None, "score": 0.0}
        query_vector = self.vectorizer.transform([question])
        scores = cosine_similarity(query_vector, self.document_matrix).flatten()
        best_index = int(scores.argmax())
        score = float(scores[best_index])
        chunk = self.chunks[best_index]
        if score < self.relevance_threshold:
            return {
                "answer": ("I couldn't find sufficiently relevant information in "
                           "the available handbook. Please check the handbook or "
                           "contact HR."),
                "matched": False, "source": None, "score": score
            }
        return {"answer": chunk["text"], "matched": True,
                "source": chunk["source"], "score": score}
