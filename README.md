 Rock–Paper–Scissors–Plus | AI Game Referee

This project implements a conversational AI referee for the game **Rock–Paper–Scissors–Plus**.
The referee enforces rules, tracks game state across turns, and automatically ends the game after three rounds.

Game Rules
- Best of 3 rounds
- Valid moves: rock, paper, scissors, bomb
- Bomb can be used only once per player
- Bomb beats all other moves
- Invalid input wastes the round
- Game ends automatically after 3 rounds

 Architecture Overview
- **Intent Understanding**: Parses and validates user input
- **Game Logic**: Determines round outcome and enforces bomb constraints
- **State Management**: Maintains round count, scores, and bomb usage
- **Response Generation**: Provides clear round-by-round feedback

 How to Run
```bash
python game_referee.py
dir


