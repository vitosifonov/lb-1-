# Лабораторная работа 9 — Крестики-нолики
# Сивка Виталий, ОКБИ-305

import random

print("=== Лабораторная 9: Крестики-нолики ===")

def check_winner(board):
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b,c in lines:
        if board[a] == board[b] == board[c] != ' ':
            return board[a]
    return None

def ai_move(board):
    empty = [i for i, x in enumerate(board) if x == ' ']
    return random.choice(empty)

wins = {'X': 0, 'O': 0, 'draw': 0}
for game in range(20):
    board = [' '] * 9
    turn = 'X'
    for _ in range(9):
        move = ai_move(board)
        board[move] = turn
        winner = check_winner(board)
        if winner:
            wins[winner] += 1
            break
        turn = 'O' if turn == 'X' else 'X'
    else:
        wins['draw'] += 1

print("Результаты 20 партий:", wins)
print("Пример доски:")
print(board[:3])
print(board[3:6])
print(board[6:])
