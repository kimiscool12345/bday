import time
import sys

# Function to simulate typing effect
def type_print(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()  # Move to the next line

# Ask for the user's birthday
birthday = input("Type your birthday (YYYY-MM-DD): ")

# List of lines for the birthday song
song_lines = [
    "♫ Happy birthday to you ♫",
    "♫ Happy birthday to you ♫",
    "♫ Happy birthday dear friend ♫",
    "♫ Happy birthday to you! ♫"
]

# Repeat the song to make it longer
print("\n🎵 Playing your birthday song... 🎵\n")
for i in range(3):  # Repeat 3 times for a long song
    for line in song_lines:
        type_print(line, 0.07)
        time.sleep(1.2)  # Wait between lines

# Special birthday message
print("\n🎉🎂 Happy Birthday! 🎂🎉")
type_print(f"Wishing you a fantastic day filled with joy and fun, on {birthday}!", 0.04)
type_print("May all your dreams come true this year! ✨", 0.04)
type_print("Enjoy your special day to the fullest! 🎈🎁", 0.04)

