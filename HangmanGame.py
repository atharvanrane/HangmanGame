import random

class HangmanGame:
    def __init__(self):
        self.wordlist = ["Zindagi na Milegi Dobara", "Dhurandhar", "The Martian", "Bhoot Bangla", "Interstellar", "Pushpa : The Rise", "Tere Ishk Mein", "Haq", "Raazi", "Saiyaara", "Animal", "Inception"]
        self.secretword = random.choice(self.wordlist).upper()
        self.guesses = []
        self.lives = 6

    def display_word(self):
        display = ""
        # We define vowels here so we can check against them easily
        vowels = {'A', 'E', 'I', 'O', 'U'}

        for letter in self.secretword:
            # Reveal the letter IF:
            # 1. It's a vowel
            # 2. It's a space
            # 3. It's a letter the user has already guessed
            if letter in vowels or letter == " " or letter in self.guesses:
                display += letter
            else:
                display += "_"
        return display

    def userguess(self, letter):
        # This line makes the letter uppercase BEFORE any other code runs
        letter = letter.upper()

        if letter in self.guesses:
            print("You have already guessed this letter!!")

        elif letter not in self.secretword:
            self.lives -= 1
            print("Wrong letter!!")

        else:
            self.guesses.append(letter)

def main():
    game = HangmanGame()
    print("Hey!! Welcome to the Hangman Game!!")
    print("You have to guess the name of the movie by entering the missing letters.")
    while game.lives > 0:
        print("\n" + "=" * 20)
        print(f"Word: {game.display_word()}")
        print(f"Lives left: {game.lives}")
        guess = input("Enter your letter guess - ")
        game.userguess(guess)


            # Win Condition
        if "_" not in game.display_word():
            print("\nYOU WON! The word was: " + game.secretword)
            break

            # Loss Condition
        if game.lives == 0:
            print("\nGAME OVER! The word was: " + game.secretword)
if __name__ == "__main__":
    main()


