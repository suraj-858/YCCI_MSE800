# Use names beginning with the prefixs like is_or can_ for boolean variables and functions examplesU

# def can_move(row, column):
#     return 0 <= row < 8 and 0<= column < 8
# print(can_move(3, 5))
# print(can_move(2, 4))

# Using elif instead of else if
# Temprature converter
# Temprature_input = input("Enter the temperature following with C and F prefix:")
# #checking wheather it is celsius or farenheit or invalid input from the user

# if Temprature_input.startswith(("C", "F")) and Temprature_input[1:].isdigit():
#     confirmDigit = int(Temprature_input[1:])
#     print(confirmDigit)
#     if Temprature_input.startswith("C"):
#         converted_celsius_to_farenheit = round((confirmDigit * 9/5) +32, 2)
#         print(f"{Temprature_input} degrees Celsius is converted to {converted_celsius_to_farenheit}°F")

#     elif Temprature_input.startswith("F"):
#         converted_fahrenheit_to_Celsius = round((confirmDigit - 32) * 9/5, 2)
#         print(f"{Temprature_input} degrees Farenheit is converted to {converted_fahrenheit_to_Celsius}°C")

# else:
#     print("Invalid Input Please enter the temprature with correct 'C or F' prefix ")

# strings = ['hello', 'world', 'python']
# print(''.join(strings))
# print(','.join(strings))
# print('\n'.join(strings))
# print('-'.join(strings))
# print("".join(strings))

       
        
L =[1,2,2,3]
L2 = [4,5]

L.append(4)
last_item = L.pop()
index = L.index(2)
count = L.count(2)
L.extend(L2)
combined_list = L + L2

L.insert(1, 2)
L.remove(2)
L.pop(2)

bird_counts = {'kea':42, 'weka':14, 'kiwi':56}
bird_counts.get('kea')

bird_counts.get('hereru', 99)
# do every excersice which is in the teams

