"""
Rock Paper Scissors with AI
- Computer learns user pattern and predicts next move
- If user repeats same move, AI counters it
- Features: Scoreboard, Best of 5 Rounds, Play Again
"""
import random

CHOICES = ["rock", "paper", "scissors"]

# Which move beats which?
# rock beats scissors, paper beats rock, scissors beats paper
WINNING_MOVE = {
    "rock": "paper",      # To beat rock, play paper
    "paper": "scissors", # To beat paper, play scissors
    "scissors": "rock"   # To beat scissors, play rock
}

def get_computer_move(user_history):
    """
    AI Logic:
    - If user played same move last 2 times, user will likely repeat it.
    - So AI plays the winning move against it.
    - Otherwise, play random.
    """
    if len(user_history) >= 2 and user_history[-1] == user_history[-2]:
        last_move = user_history[-1]
        print("(AI detected your pattern!)")
        return WINNING_MOVE[last_move]
    return random.choice(CHOICES)

def check_winner(user, computer):
    """Return 'user', 'computer' or 'draw'"""
    if user == computer:
        return "draw"
    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        return "user"
    else:
        return "computer"

# Main Game
print("=" * 45)
print("   ROCK PAPER SCISSORS WITH AI")
print("=" * 45)
print("Best of 5 Rounds! Type: rock / paper / scissors\n")

user_score = 0
computer_score = 0
user_history = []

for round_no in range(1, 6):
    print(f"--- Round {round_no} ---")
    user_choice = input("Your Move: ").lower().strip()

    if user_choice not in CHOICES:
        print("Invalid! Please type rock / paper / scissors\n")
        continue

    computer_choice = get_computer_move(user_history)
    print(f"Computer: {computer_choice}")
    user_history.append(user_choice)

    result = check_winner(user_choice, computer_choice)

    if result == "draw":
        print("Result: Draw!")
    elif result == "user":
        print("Result: You Win This Round! 🎉")
        user_score += 1
    else:
        print("Result: Computer Wins This Round! 🤖")
        computer_score += 1

    print(f"Score -> You: {user_score} | Computer: {computer_score}\n")

print("=" * 45)
print("FINAL RESULT")
if user_score > computer_score:
    print("🏆 YOU WON THE GAME!")
elif computer_score > user_score:
    print("🤖 COMPUTER WON THE GAME!")
else:
    print("🤝 IT'S A DRAW!")
print("=" * 45)