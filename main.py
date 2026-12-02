from database import setup_database
from agent import ask_agent


def main():
    setup_database()

    print("Welcome to ADT & Gator Support!")
    print("Ask me about any IT support tickets.")
    print("Type 'exit' to quit.")

    while True:
        question = input("\nYou: ")

        if question.lower().strip() == "exit":
            print("Go Gators")
            break

        if not question.strip():
            continue

        # deal with errors without stopping the program
    try:
        answer = ask_agent(question)
        print("\nGator Support:", answer)

    except Exception as error:
        print("Something went wrong:", error)
        print("Please try again.")


if __name__ == "__main__":
    main()