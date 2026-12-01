
# number = float(input("enter the number:"))
# def square(number:float) -> float:
#     return print(number * number)

# square(number) #square of 5

# def fahrenheit(degrees_c):
#     degrees_f =(9.0/5.0) * degrees_c + 32.0
#     return degrees_f;

# def print_highest_mark(marks):
#     print(max(marks))

# def highest_mark(marks):
#     return max(marks)

# marks =[78, 92, 58]

# print_highest_mark(marks)
# top = highest_mark(marks)

# print(top + 5)

s= "hello world"

def capitalize(s:str):
    print(s.capitalize());

capitalize(s);

def find(substring, begin, end):
    print(s.find("world", 0, 5));

find(s, 0,2);

def lower(s):
    print(s.lower())

lower(s)

def upper(s):
    print(s.upper());

upper(s);


Person_name = str(input("Enter your name"));

def findthespace(substring):
    findthespace = Person_name.find(" ")
    first_name = Person_name[0:findthespace]
    last_name = Person_name[findthespace+1:]
    corrected_first_name = first_name.capitalize();
    corrected_last_name = last_name.capitalize();
    print("Hi", corrected_first_name, corrected_last_name);



findthespace(Person_name);