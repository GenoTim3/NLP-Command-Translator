from translator.translator import Translator

def main():
    print("Natural Language → Command Translator (LLama3, Ollama)")
    print("Type 'exit' to quit.\n")

    translator = Translator(model="llama3")

    while True:
        user_input = input("> ")

        if user_input.lower() in ["exit", "quit"]:
            break

        result = translator.translate(user_input)
        print("\nGenerated Command/Code:")
        print(result)
        print("\n---\n")

if __name__ == "__main__":
    main()
