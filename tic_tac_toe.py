
#   Tic-Tac-Toe game
#   Author: Mykola-Lopushenko
#   Date: 09-11-2025

"""
Description:
    A simple Tic-Tac-Toe game implemented by Python.
    This module defines the game board, functions to check available moves,
    print the board, and determine the winner.
"""

import math
from typing import List, Optional, Tuple

HUMAN = "X"
AI = "O"

def empty_cells(board):
    return [i for i, c in enumerate(board) if c == " "]

def print_board(board):
    rows = [" | ".join(board[i:i+3]) for i in range(0, 9, 3)]
    print("\n---------\n".join(rows))

def winner(board):
    win_lines = [
        (0,1,2),(3,4,5),(6,7,8),  # rows
        (0,3,6),(1,4,7),(2,5,8),  # cols
        (0,4,8),(2,4,6)           # diagonals
    ]
    for a,b,c in win_lines:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None

def game_over(board):
    return winner(board) is not None or not empty_cells(board)

def score(board, depth):
    w = winner(board)
    if w == AI:
        # If AI wins: give a positive score and subtract depth so quicker wins get higher scores
        return 100 - depth
    if w == HUMAN:
        # If Human wins: give a negative score and add depth so later losses are not as bad as quick ones
        return depth - 100
        # If no winner (draw), return neutral score
    return 0

def minimax(board, player, depth=0):
    if game_over(board):
        return score(board, depth), None

    best_val = -math.inf if player == AI else math.inf
    best_move = None

    for move in empty_cells(board):
        board[move] = player
        val, _ = minimax(board, AI if player == HUMAN else HUMAN, depth + 1)
        board[move] = " "

        if player == AI and val > best_val:
            best_val, best_move = val, move
        if player == HUMAN and val < best_val:
            best_val, best_move = val, move
    return best_val, best_move

def human_move(board):
    valid = empty_cells(board)
    while True:
        try:
            pos = int(input("Your move (1-9): ")) - 1
            if pos < 0 or pos > 8:
                print("Out of range! Please enter a number between 1 and 9.")
                continue
            if pos in valid:
                board[pos] = HUMAN
                return
            print("Cell is occupied. Try again.")
        except ValueError:
            print("Invalid input! Please enter a number 1-9.")

def ai_move(board):
    best_val, move = minimax(board, AI)
    board[move] = AI

def game():
    board = [" "] * 9
    print("Tic-Tac-Toe. You are X, AI is O.")
    print("Positions:")
    print("1 2 3\n4 5 6\n7 8 9\n")

    turn = HUMAN    # you may change to AI, and the AI starts the game
    while not game_over(board):
        print_board(board); print()
        if turn == HUMAN:
            human_move(board)
            turn = AI
        else:
            ai_move(board)
            turn = HUMAN

    print_board(board)
    w = winner(board)
    if w:
        print(f"\nWinner: {w}")
    else:
        print("\nDraw!")

if __name__ == "__main__":
    game()