"""Command-line entry point for the Structured Tool Calling project."""
from dotenv import load_dotenv
from assistant import ToolCallingAssistant

def main():
    load_dotenv()
    assistant = ToolCallingAssistant()
    print("\n=== Maintenance Cost Assistant ===")
    print("Ask to calculate downtime, estimate repair cost, or summarize a report.")
    print("Type 'exit' to quit.\n")
    while True:
        query = input("You: ").strip()
        if query.lower() in {"exit", "quit"}:
            print("Assistant: Goodbye!")
            break
        if not query:
            print("Assistant: Please enter a request.")
            continue
        response = assistant.handle(query)
        print("\nAssistant:", response["message"])
        if response.get("tool_result"):
            print("Structured result:")
            import json
            print(json.dumps(response["tool_result"], indent=2, ensure_ascii=False))
        print()

if __name__ == "__main__":
    main()
