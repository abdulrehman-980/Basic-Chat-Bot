import random


# ------------------ FUNCTIONS ------------------

def show_heading():
    print("=" * 45)
    print("       BASIC CHATBOT PROJECT")
    print("=" * 45)


def greet(name):
    print(f"\nChatbot: Hello {name}!")
    print("Chatbot: Type 'help' to see commands.\n")


def calculator():

    try:
        num1 = float(input("First Number: "))
        operator = input("Operator (+ - * /): ")
        num2 = float(input("Second Number: "))

        if operator == "+":
            print("Result =", num1 + num2)

        elif operator == "-":
            print("Result =", num1 - num2)

        elif operator == "*":
            print("Result =", num1 * num2)

        elif operator == "/":

            if num2 == 0:
                print("Cannot divide by zero")

            else:
                print("Result =", num1 / num2)

        else:
            print("Invalid operator")

    except:
        print("Invalid input")


def chatbot(user_name):

    motivation = [
        "Keep improving every day.",
        "Small progress is still progress.",
        "Practice makes skills stronger."]

    while True:

        user = input(f"{user_name}: ").lower()

        if user in ["hello", "hi", "hey"]:
            print("Chatbot: Hello!")

        elif user == "how are you":
            print("Chatbot: I'm fine, thanks!")

        elif user == "your name":
            print("Chatbot: My name is AlphaBot.")

        elif user == "motivate me":
            print("Chatbot:", random.choice(motivation))

        elif user == "calculate":
            calculator()

        elif user == "help":

            print("""
Available Commands:

hello
how are you
your name
motivate me
calculate 
bye""")

        elif user == "bye":
            print("Chatbot: Goodbye!")
            break

        else:
            print("Chatbot: I didn't understand.")


# ------------------ MAIN PROGRAM ------------------

show_heading()

name = input("Enter your name: ")

greet(name)

chatbot(name)