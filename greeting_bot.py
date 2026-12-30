
while True:
    name = input("Enter your name: ")

    print(f"Hello {name}! Welcome to Python Internship.")

    choice = input("Do you want to continue? (yes/no): ")

    if choice.lower() == "no":
        print("Goodbye! Have a nice day.")
        break

