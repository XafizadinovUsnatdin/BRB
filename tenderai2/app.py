from agent.router import ConversationMemory, answer_question


def main():
    memory = ConversationMemory()

    print("\nTenderAI agent started\n")
    print("Type 'exit' to stop.\n")

    while True:
        question = input("User: ").strip()
        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            break

        result = answer_question(question, memory)
        print("\nAI:", result["answer"], "\n")


if __name__ == "__main__":
    main()
