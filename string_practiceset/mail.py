from datetime import date
name = input("Please enter your name: ")
date = date.today()
letter = f'Dear {name},\nYou are selected\n{date}'
print(letter)