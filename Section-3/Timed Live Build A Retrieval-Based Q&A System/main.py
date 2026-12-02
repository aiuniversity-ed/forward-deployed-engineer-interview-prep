from pathlib import Path
from qa_system import DocumentQASystem

BASE_DIR = Path(__file__).resolve().parent

def main():
    print("=" * 60)
    print("EMPLOYEE HANDBOOK - DOCUMENT Q&A")
    print("=" * 60)

    qa = DocumentQASystem(
        data_dir=BASE_DIR / "data",
        chunk_size=90,
        overlap=20,
        relevance_threshold=0.35,
    )

    try:
        qa.load_documents()
        qa.build_index()
    except (FileNotFoundError, ValueError) as exc:
        print(f"Could not prepare the system: {exc}")
        return

    print("\nAsk a question about the handbook. Type 'exit' to quit.\n")
    while True:
        question = input("Your question: ").strip()
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if not question:
            print("Please enter a question.\n")
            continue

        result = qa.ask(question)
        print("\nAnswer:")
        print(result["answer"])
        if result["matched"]:
            print(f"Source: {result['source']}")
        print(f"Relevance score: {result['score']:.3f}")
        print("-" * 60)

if __name__ == "__main__":
    main()
