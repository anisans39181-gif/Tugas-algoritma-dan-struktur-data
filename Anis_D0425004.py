#!/usr/bin/env python3
"""
Tic Tac Toe - Terminal game
Mode: 2-player lokal atau 1-player vs AI (Minimax)
Simpan sebagai tic_tac_toe.py dan jalankan: python tic_tac_toe.py
"""

from typing import List, Optional, Tuple
import math
import random

BOARD_POS = """
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
"""

class TicTacToe:
    def __init__(self):
        # board as list of 9 chars: ' ' empty, 'X', 'O'
        self.board: List[str] = [' '] * 9

    def reset(self):
        self.board = [' '] * 9

    def display(self):
        b = self.board
        print(f" {b[0]} | {b[1]} | {b[2]}")
        print("---+---+---")
        print(f" {b[3]} | {b[4]} | {b[5]}")
        print("---+---+---")
        print(f" {b[6]} | {b[7]} | {b[8]}")

    def available_moves(self) -> List[int]:
        return [i for i, v in enumerate(self.board) if v == ' ']

    def make_move(self, pos: int, player: str) -> bool:
        if 0 <= pos < 9 and self.board[pos] == ' ':
            self.board[pos] = player
            return True
        return False

    def winner(self) -> Optional[str]:
        b = self.board
        lines = [
            (0,1,2), (3,4,5), (6,7,8),  # rows
            (0,3,6), (1,4,7), (2,5,8),  # cols
            (0,4,8), (2,4,6)            # diags
        ]
        for (i,j,k) in lines:
            if b[i] == b[j] == b[k] and b[i] != ' ':
                return b[i]
        if ' ' not in b:
            return 'Draw'
        return None

# ------------ AI (Minimax) ------------
def minimax(board: TicTacToe, player: str, maximizing: bool, ai_player: str, human_player: str) -> Tuple[int, Optional[int]]:
    """
    Returns tuple (score, move_index)
    score: +1 = ai win, -1 = ai loss, 0 = draw
    """
    result = board.winner()
    if result is not None:
        if result == ai_player:
            return (1, None)
        elif result == human_player:
            return (-1, None)
        else:
            return (0, None)

    if maximizing:
        best_score = -math.inf
        best_move = None
        for m in board.available_moves():
            board.make_move(m, ai_player)
            score, _ = minimax(board, player, False, ai_player, human_player)
            board.make_move(m, ' ')  # undo
            if score > best_score:
                best_score = score
                best_move = m
        return (best_score, best_move)
    else:
        best_score = math.inf
        best_move = None
        for m in board.available_moves():
            board.make_move(m, human_player)
            score, _ = minimax(board, player, True, ai_player, human_player)
            board.make_move(m, ' ')
            if score < best_score:
                best_score = score
                best_move = m
        return (best_score, best_move)

def ai_best_move(board: TicTacToe, ai_player: str, human_player: str) -> int:
    # If first move, choose center or random corner for variation
    if len(board.available_moves()) == 9:
        return 4  # center
    score, move = minimax(board, ai_player, True, ai_player, human_player)
    if move is None:
        return random.choice(board.available_moves())
    return move

# ------------ Game loop & I/O ------------
def ask_move(player: str, board: TicTacToe) -> int:
    while True:
        try:
            s = input(f"Giliran {player}. Masukkan posisi (1-9) atau 'm' untuk melihat peta posisi: ").strip()
            if s.lower() == 'm':
                print("Posisi papan:")
                print(BOARD_POS)
                continue
            pos = int(s) - 1
            if pos not in range(9):
                print("Nomor harus antara 1 sampai 9.")
                continue
            if board.board[pos] != ' ':
                print("Posisi sudah terisi, pilih yang lain.")
                continue
            return pos
        except ValueError:
            print("Input tidak valid. Masukkan angka 1-9 atau 'm'.")

def play():
    game = TicTacToe()
    print("=== Tic Tac Toe ===")
    print("Pilih mode:")
    print("1) 2 pemain (dua orang di satu keyboard)")
    print("2) 1 pemain vs Komputer (AI optimal)")
    mode = input("Mode (1/2) [default 1]: ").strip() or "1"

    if mode == "2":
        # choose side
        human = ''
        while human not in ['X','O']:
            human = input("Pilih simbol Anda (X atau O). X mulai dulu: ").strip().upper()
        ai = 'O' if human == 'X' else 'X'
        current = 'X'  # X selalu mulai
        game.reset()
        print("Peta posisi (ketik 'm' saat diminta posisi):")
        print(BOARD_POS)
        while True:
            print("\nPapan sekarang:")
            game.display()
            if current == human:
                pos = ask_move(human, game)
                game.make_move(pos, human)
            else:
                print("Komputer berpikir...")
                pos = ai_best_move(game, ai, human)
                game.make_move(pos, ai)
                print(f"Komputer memilih posisi {pos+1}.")
            res = game.winner()
            if res is not None:
                print("\nPapan akhir:")
                game.display()
                if res == 'Draw':
                    print("Hasil: Seri!")
                else:
                    print(f"Pemenang: {res}")
                break
            current = 'O' if current == 'X' else 'X'
    else:
        # 2-player mode
        game.reset()
        current = 'X'
        print("Mode 2 pemain. Peta posisi (ketik 'm' saat diminta posisi):")
        print(BOARD_POS)
        while True:
            print("\nPapan sekarang:")
            game.display()
            pos = ask_move(current, game)
            game.make_move(pos, current)
            res = game.winner()
            if res is not None:
                print("\nPapan akhir:")
                game.display()
                if res == 'Draw':
                    print("Hasil: Seri!")
                else:
                    print(f"Pemenang: {res}")
                break
            current = 'O' if current == 'X' else 'X'

if __name__ == "__main__":
    play()
