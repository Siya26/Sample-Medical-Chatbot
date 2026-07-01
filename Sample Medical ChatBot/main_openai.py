from knowledge_base import KNOWLEDGE_BASE
from retrieval import BM25Index
from generate_openai import generate_answer


def print_ledger(results):
    if not results:
        print("  (no passages matched)")
        return
    for r in results:
        print(f"  [{r.doc.id}] score={r.score:.2f}  {r.doc.title}")


def main():
    index = BM25Index(KNOWLEDGE_BASE)
    print("RAG chatbot (OpenAI) ready. Ask a question, or type 'quit' to exit.\n")

    while True:
        query = input("You: ").strip()
        if not query:
            continue
        if query.lower() in {"quit", "exit"}:
            break

        results = index.retrieve(query, top_k=3)

        print("\nRetrieved:")
        print_ledger(results)

        answer = generate_answer(query, results)
        print(f"\nBot: {answer}\n")


if __name__ == "__main__":
    main()
