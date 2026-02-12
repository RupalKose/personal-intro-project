# ==============================================
# Project Title: Personal Welcome Program
# Developed by: Rupal Kose
# Description: This program collects user details
#              and displays a personalized message.
# ==============================================

# Taking user input
name = input("What is your name? ")
age = input("How old are you? ")
hobby = input("What is your favorite hobby? ")
city = input("Which city are you from? ")
goal = input("What is your career goal? ")

# Displaying formatted welcome message
print("\n" + "=" * 50)
print(f"🎉 Welcome {name}! 🎉")
print("=" * 50)
print(f"You are {age} years old.")
print(f"You live in {city}.")
print(f"You love {hobby}.")
print(f"Your goal is to become {goal}.")
print("\nKeep working hard and never stop learning 🚀")
print("=" * 50)
