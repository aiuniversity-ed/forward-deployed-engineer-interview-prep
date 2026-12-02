# Employee Handbook Document Q&A

A runnable retrieval-based Q&A demo. It reads `.txt` files, splits them into
overlapping word chunks, builds a TF-IDF index, and retrieves the best matching
passage using cosine similarity.

**Important:** This is retrieval, not LLM-generated answering. It returns the
matching passage directly and does not call an external API.

## Project structure

- `main.py` — command-line application
- `qa_system.py` — document loading, chunking, indexing, retrieval and fallback
- `data/employee_handbook.txt` — sample handbook
- `requirements.txt` — Python dependency

## Run on Windows

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
python main.py
```

## Run on macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

## Demo questions

- How many days of annual leave do full-time employees receive?
- How many days of paid sick leave are provided?
- Can employees work remotely?
- How should I submit business expenses?
- What should I do if my company laptop is lost?
- What is the company holiday party theme? (should trigger fallback)

## Configuration

The defaults are 90 words per chunk, 20 words overlap and a relevance
threshold of 0.05. These are teaching/demo values, not universal optimal
settings. TF-IDF cosine similarity is a lexical similarity score, not a
calibrated confidence probability. Tune the threshold using representative
questions.

Add more `.txt` files to `data/` and restart the app to index them. PDF/DOCX
parsing, LLM answer generation, authentication and live external APIs are not
included. The sample handbook is demonstration content, not a real company
policy.
