name = input("What's your name? ")
age = int(input("How old are you? "))

def life_left_in_weeks(age):
    years_left = 80 - age
    weeks_left = years_left * 52
    print(f"Hey {name}! You have approxiamtely {weeks_left} weeks left of life, if you were to live til 80!")

life_left_in_weeks(age)