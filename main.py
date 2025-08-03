import random
import json
import os
import time
from hangman_stages import stages

print("Welcome to the Hangman Game!\n")
user_choice = input("Type S to start the game or Q to quit the game: ").lower()
difficulty = input("Select a difficulty EASY | MEDIUM | HARD: ").lower()

def clear_console(t = 0.5):
    time.sleep(t)
    os.system("clear")

clear_console()

typed_guesses = set()
with open("data.json", "r") as f:
    data = json.load(f)

mistakes = 0
new_data = [word for  word in data if word["difficulty"] == difficulty]
word = random.choice(new_data)
word_chose = word["word"]
MAX_MISTAKES = 7
user_letters = []

for item in word_chose:
    user_letters.append("_")

if user_choice == "s":
    while True:
        art_lines = stages(mistakes).splitlines()

        info_lines = [
        f"ADVICE:  {word['advice']}",
        "WORD:    " + " ".join(user_letters),
        "GUESSES: " + ", ".join(sorted(typed_guesses)),
        "",
        f"MISTAKES: {mistakes} / {MAX_MISTAKES}"
        ]

        max_lines = max(len(art_lines), len(info_lines))
        for i in range(max_lines):
            left = art_lines[i] if i < len(art_lines) else ""
            right = info_lines[i] if i < len(info_lines) else ""
            print(f"{left:<15}   {right}")

        user_letter = input("\nType a letter: \n").lower()

        if user_letter.isdigit():
            print("\nType only letters!")
            clear_console()
            continue

        if len(user_letter) > 1:
            print("\nType only one letter!")
            clear_console()
            continue

        if user_letter in typed_guesses:
            print("Letter already used, try another!")
            clear_console()
            continue

        if user_letter == "" or user_letter == " ":
            print("Type a letter!")
            clear_console()
            continue

        typed_guesses.add(user_letter)
        
        if user_letter in word_chose:
            for index, letter in enumerate(word_chose):
                if letter == user_letter:
                    print("You got it!")
                    user_letters[index] = user_letter
            clear_console()
            
        else:
            print("Wrong!")
            mistakes += 1
            if mistakes == MAX_MISTAKES:
                print("You've lost!")
                print("Good luck next time!")
                break
            clear_console()
        
        percentage = len(word_chose) / (len(typed_guesses)) * 100
        if "_" not in user_letters:
            clear_console()

            art_lines = stages(mistakes).splitlines()
            info_lines = [
                f"ADVICE:  {word['advice']}",
                "WORD:    " + " ".join(user_letters),
                "GUESSES: " + ", ".join(sorted(typed_guesses)),
                "",
                f"MISTAKES: {mistakes} / {MAX_MISTAKES}"
            ]

            print(f"{left:<18}Congratulations you got the word!\n")

            max_lines = max(len(art_lines), len(info_lines))
            for i in range(max_lines):
                left = art_lines[i] if i < len(art_lines) else ""
                right = info_lines[i] if i < len(info_lines) else ""
                print(f"{left:<15}   {right}")
            break
elif user_choice == "q": 
    print("Goodbye")
else:
    quit()
    


