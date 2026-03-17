import time
import os

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def visualize_n_queens(n):
    board = [["." for _ in range(n)] for _ in range(n)]

    def print_board():
        clear()
        for row in board:
            print(" ".join(row))
        print("\n")
        time.sleep(0.3)

    def is_safe(row, col):
        for i in range(row):
            if board[i][col] == "Q":
                return False

        i, j = row - 1, col - 1
        while i >= 0 and j >= 0:
            if board[i][j] == "Q":
                return False
            i -= 1
            j -= 1

        i, j = row - 1, col + 1
        while i >= 0 and j < n:
            if board[i][j] == "Q":
                return False
            i -= 1
            j += 1

        return True

    def backtrack(row):
        if row == n:
            print("Solution found!")
            print_board()
            time.sleep(1)
            return True  # Stop setelah solusi telah ditemukan, tanpa ini hasil akhir akan jadi kosong.

        for col in range(n):
            if is_safe(row, col):
                board[row][col] = "Q"
                print_board()

                if backtrack(row + 1):
                    return True

                board[row][col] = "."
                print_board()

        return False

    backtrack(0)


# Run visualization
visualize_n_queens(4)
