# about_me.py

# Ask the user for their details
name = input("Enter your name: ")
age = input("Enter your age: ")
fav_language = input("Enter your favorite programming language: ")

# Print a neat profile card using an f-string
profile_card = f"""
==============================
         PROFILE CARD         
==============================
Name              : {name}
Age               : {age}
Favorite Language : {fav_language}
==============================
"""

print(profile_card)