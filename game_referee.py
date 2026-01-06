import random

# -------------------------------
# Game State
# -------------------------------
game_state = {
    "round": 1,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False
}

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]

# -------------------------------
# Rule Explanation
# -------------------------------
def explain_rules():
    print("\nWelcome to Rock–Paper–Scissors–Plus!")
    print("Rules:")
    print("1. Best of 3 rounds")
    print("2. Moves: rock, paper, scissors, bomb")
    print("3. Bomb can be used only once per player")
    print("4. Bomb beats all moves")
    print("5. Invalid input wastes the round\n")

# -------------------------------
# Validate Move
# -------------------------------
def validate_move(move, bomb_used):
    if move not in VALID_MOVES:
        return False
    if move == "bomb" and bomb_used:
        return False
    return True

# -------------------------------
# Resolve Round
# -------------------------------
def resolve_round(user_move, bot_move):
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb":
        return "user"
    if bot_move == "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if rules[user_move] == bot_move:
        return "user"
    return "bot"

# -------------------------------
# Update Game State
# -------------------------------
def update_game_state(winner, user_move, bot_move):
    if user_move == "bomb":
        game_state["user_bomb_used"] = True
    if bot_move == "bomb":
        game_state["bot_bomb_used"] = True

    if winner == "user":
        game_state["user_score"] += 1
    elif winner == "bot":
        game_state["bot_score"] += 1

    game_state["round"] += 1
    if game_state["round"] > 3:
        game_state["game_over"] = True

# -------------------------------
# Bot Move
# -------------------------------
def get_bot_move():
    if not game_state["bot_bomb_used"] and random.choice([True, False]):
        return "bomb"
    return random.choice(["rock", "paper", "scissors"])

# -------------------------------
# Main Game Loop
# -------------------------------
def run_game():
    explain_rules()

    while not game_state["game_over"]:
        print(f"--- Round {game_state['round']} ---")
        user_move = input("Enter your move: ").lower().strip()

        if not validate_move(user_move, game_state["user_bomb_used"]):
            print("Invalid move! Round wasted.\n")
            game_state["round"] += 1
            if game_state["round"] > 3:
                game_state["game_over"] = True
            continue

        bot_move = get_bot_move()
        winner = resolve_round(user_move, bot_move)
        update_game_state(winner, user_move, bot_move)

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")

        if winner == "draw":
            print("Result: Draw\n")
        elif winner == "user":
            print("Result: You win this round!\n")
        else:
            print("Result: Bot wins this round!\n")

    print("=== Game Over ===")
    print(f"Your score: {game_state['user_score']}")
    print(f"Bot score: {game_state['bot_score']}")

    if game_state["user_score"] > game_state["bot_score"]:
        print("🏆 You win the game!")
    elif game_state["user_score"] < game_state["bot_score"]:
        print("🤖 Bot wins the game!")
    else:
        print("🤝 The game is a draw!")

# -------------------------------
# Start
# -------------------------------
if __name__ == "__main__":
    run_game()
