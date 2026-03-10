from agent import ReasoningAssistant


def main():
    agent = ReasoningAssistant()
    print("Reasoning Assistant ready. Type 'exit' to quit.")

    while True:
        user_input = input("\nYou: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break

        answer = agent.ask(user_input)
        print("Agent:", answer)


if __name__ == "__main__":
    main()