import chess
import random

board = chess.Board()

while not board.is_game_over():
    print(board)
    move = input("Enter your move: ")

    try:
        board.push_uci(move)

    except ValueError:
        print("Invalid move.")
        continue

    if board.is_game_over():
        break

    computer_move = random.choice(list(board.legal_moves))
    board.push(computer_move)
    print("Computer played:", computer_move)

print(board)
print("Game over!")
print("Result:", board.result())