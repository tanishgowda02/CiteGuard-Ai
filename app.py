from src.rag import ask_citeguard

print("=== CiteGuard CLI ===")
print("Ask any question about your uploaded PDFs. Type 'exit' to quit.\n")

while True:
    question = input("You: ").strip()
    if not question:
        continue
    if question.lower() in {"exit", "quit"}:
        print("Goodbye!")
        break

    result = ask_citeguard(question)
    print(f"\nCiteGuard: {result['answer']}")

    pages = [f"Page {s['page']} ({s['source']})" for s in result["sources"]]
    print(f"Retrieved: {', '.join(pages)}\n")