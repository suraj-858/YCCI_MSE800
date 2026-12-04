# print("hello world");
# print("one", "two", "three");
# print("one", "two", sep ="-");
# print("hello", end ="!");
# age = int(input("enter your age:"))
# height = float(input("Height in meters:"))
# name = str(input("Enter your name:",));
# print(age, height);


# print("Your name is ", name, "and your age", age, "years old and", age, "meters tall")
# item1 = str(input("enter item1"));
# item2 = str(input("enter item2"));
# item3 = str(input("enter item3"));

# total = (item1 * 2 + item2 * 3 + item3 * 4);
# total = (10 + 20 + 
#         30 + 40 + 
#         + 50);
# print(total);
from Week03_Exercise import area, circumference
def main():

        radius = 2
        circle_area = area(radius)
        circle_circumference = circumference(radius)
        print(f"Area: {circle_area}")
        print(f"Circumference: {circle_circumference}")

if __name__ == '__main__':
    main()