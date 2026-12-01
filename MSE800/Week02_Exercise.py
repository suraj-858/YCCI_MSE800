# BMI calculator and Interpretation
weight = float(input('Enter your body weight in kg: '))
height = float(input('Enter your height in meters: '))

Bmi = weight/(height **2)
print(f"Your BMI score is: {Bmi:.2f}")

if Bmi < 18.5 :
    print("According to your BMI score you are underweight")

elif  18.5 <= Bmi < 24.9 :
    print("According to your BMI score you are Normal.")

else:
    print("According to your BMI score you are overweight")


#Grade Classifier
Scores = list(map(float, input("Enter your scores: ").split()))

for score in Scores:
    if score >= 90 :
        print(f"For the score {score}, Your grade is A")
    elif 80 <= score <= 89:
        print(f"For the score {score}, Your grade is B")
    elif 70 <= score <= 79:
        print(f"For the score {score}, Your grade is C")
    elif 60 <= score <= 69:
        print(f"For the score {score}, Your grade is D")
    elif score < 60 :
        print(f"For the score {score}, Your grade is F")
    else:
        print("Enter score between 0 to 100")

#simple book management system

Books = []

while True:
    command = input("\n Enter command (ADD, REMOVE, SEARCH, EXIT): ")

    #adding the book
    if command.startswith("ADD "):
        try:
            title, author = command[4:].split(",", 1)
            title = title.strip()
            author = author.strip()

            if not title or not author:
                print("Invalid input. Please use ADD, REMOVE, or SEARCH followed" \
                "by the book title and author")

                continue

            if any(Book["title"].lower() == title.lower() for Book in Books):
                print("Book already exist")
            else:
                Books.append({"title": title, "author": author})
                print(f"book added:{title} by {author}")

        except ValueError:
            print("Invalid input. Pease use ADD, SEARCH, or REMOVE followed by the book" \
            "title and author")

    elif command.startswith("REMOVE "):
        title = command[7:].strip()

        if not title:
            print("Invalid input please enter a book title")
            continue

        for Book in Books:
            if Book["title"].lower() == title.lower():
                Books.remove(Book)
                print(f"Book removed: {title}")
                break
            else:
                print("Book not found.")

    #seraching for books
    elif command.startswith("SEARCH "):
        title = command[7:].strip()

        if not title:
            print("Invalid input please enter a book title")
            continue

        for Book in Books:
            if Book["title"].lower() == title.lower():
                print(f"Book found: {Book['title']} by {Book['author']}")
                break
        else:
            print("Book not found.")

    elif command == "EXIT":
        print("Exiting Book Management System")
        break

    else:
         print("Invalid input. Pease use ADD, SEARCH, or REMOVE followed by the book" \
                    "title and author")    


# Expense Tracker
expenses = {
    "Food": [],
    "Utilities": [],
    "Entertainment": [],
    "Transportation":[],
    "Healthcare":[]
}

def add_expenses():

    command = input("Enter expenses (Food $40): ").strip()

    try:
        category, amount = command.split("$", 1)
        category = category.title()
        amount = float(amount.strip())

        if amount <= 0:
            print("Enter the valid amount above 0")
        elif category not in expenses:
            print("Enter the valid category")

        else:
            expenses[category].append(amount)
            print(f"${amount:.2f} added to {category} successfully.")
        #validate expenses
    
    except ValueError:
        print("Invalid Input. Use the format: Food $30")

def sum_category():

    category = input("Enter the category name (Food)").strip().title()

    
    if category not in expenses:
        print("Enter the valid Category")

    else:
        totalCategorySum = sum(expenses[category])
        print(f"Total expenses for {category}: ${totalCategorySum:.2f}")

def Avg_category():

    print("\n ----------- Expense Summary -------------")

    for category, amount in expenses.items():
        total = sum(amount)

        if len(amount) > 0:
            average = total / len(amount)
        else:
            average = 0

        print(f"\nCategory: {category}")
        print(f"Total: ${total:.2f}")
        print(f"Average: ${average:.2f}")


while True:

    print("\n------------- Expenses Tracker--------------")
    print("1. Add Expense")
    print("2. View Category Total")
    print("3. View All Expenses and Average")
    print("4. Exit")

    choice = input("Choose an option (1-4): ").strip()

    if choice == "1":
        add_expenses()

    elif choice == "2":
        sum_category()

    elif choice == "3":
        Avg_category()

    elif choice == "4":
        print("Thank you for using Expense Tracker")
        break

    else:
        print("Invalid choice. Please select between 1 and 4.")