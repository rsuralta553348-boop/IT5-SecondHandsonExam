import random

class lotteryGame:
    def __init__(self):
        self.winning_numbers = set(random.sample(range(1, 61), 6))

    def play(self, playerNumbers):
        playerSet = set(playerNumbers)
        
        match = self.winning_numbers.intersection(playerSet)

        if len(match) == 6:
            prize = 1_000_000 
        else:
            prize = len(match) * 1000 

        print(f"Winning Numbers: {sorted(self.winning_numbers)}")
        print(f"Your Numbers:   {sorted(playerSet)}")
        print(f"Matches: {len(match)} → {sorted(match)}")
        print(f"Prize: ₱{prize:,}")

        return prize

if __name__ == "__main__":
    playerNumbers = []
    print("Enter 6 numbers between 1 and 60:")
    while len(playerNumbers) < 6:
        try:
            num = int(input(f"Number {len(playerNumbers)+1}: "))
            if 1 <= num <= 60 and num not in playerNumbers:
                playerNumbers.append(num)
            else:
                print("Invalid or duplicate number. Try again.")
        except ValueError:
            print("Please enter a valid number.")

    game = lotteryGame()
    game.play(playerNumbers)