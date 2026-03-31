hangman_words = [
    "python", "banana", "castle", "puzzle", "window", "rocket", "guitar", "jungle", "pirate", "planet",
    "wizard", "island", "button", "silver", "monster", "zombie", "market", "dragon", "school", "animal",
    "orange", "laptop", "garden", "cookie", "pencil", "bridge", "circus", "doctor", "butter", "camera",
    "notebook", "computer", "internet", "keyboard", "backpack", "elephant", "umbrella", "sandwich", "airplane", "dolphin",
    "football", "calendar", "rainbow", "mountain", "triangle", "diamond", "kangaroo", "sunshine", "volcano", "snowflake",
    "avocado", "penguin", "building", "chicken", "freedom", "journey", "lantern", "monster", "painter", "recycle",
    "tornado", "unicorn", "village", "whistle", "xylophone", "yogurt", "zeppelin", "library", "science", "treasure",
    "weather", "bicycle", "holiday", "mailbox", "balloon", "blanket", "caramel", "fiction", "gravity", "hammock"
]
import random
import sys

hangman_stages = [
    """
     +---+
     |   |
         |
         |
         |
         |
    =========
    """,  # 0 wrong guesses
    """
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    """,  # 1 wrong guess
    """
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    """,  # 2 wrong guesses
    """
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    """,  # 3 wrong guesses
    """
     +---+
     |   |
     O   |
    /|\\  |
         |
         |
    =========
    """,  # 4 wrong guesses
    """
     +---+
     |   |
     O   |
    /|\\  |
    /    |
         |
    =========
    """,  # 5 wrong guesses
    """
     +---+
     |   |
     O   |
    /|\\  |
    / \\  |
         |
    =========
    """   # 6 wrong guesses — GAME OVER
]


random.shuffle(hangman_words)
length=len(hangman_words[0])
word=hangman_words[0]
print("Welcome to hangman!")
print(hangman_stages[0])

so_far=[]
amount_wrong=0
print('Word to guess:'+'_ '*length)
for lengths in range(length):
    so_far.append('_')
while(1):
    first=input('Guess a letter: ')
    if first in word:
        print('✅')
        for found in range (length):
            if word[found] == first:
                so_far[found]=first
        print(f'Word to guess {" ".join(so_far)}')
    else:
        amount_wrong +=1
        if amount_wrong == 6:
            print('Game Over!')
            print(f'The word was {word}.')

            sys.exit()
        print(hangman_stages[amount_wrong])
        print(f'You have {amount_wrong}/6 wrong.')
        print(f'Word to guess {" ".join(so_far)}')