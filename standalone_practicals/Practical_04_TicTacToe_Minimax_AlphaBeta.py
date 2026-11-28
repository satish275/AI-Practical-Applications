"""Practical 4: play Tic-Tac-Toe against a Minimax or Alpha-Beta AI."""
import math

WIN_LINES = ((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6))


def winner(board, mark):
    return any(all(board[i] == mark for i in line) for line in WIN_LINES)


def score(board):
    if winner(board, "X"):
        return 1
    if winner(board, "O"):
        return -1
    if " " not in board:
        return 0
    return None


def minimax(board, maximizing, alpha=-math.inf, beta=math.inf, prune=True):
    result = score(board)
    if result is not None:
        return result
    best = -math.inf if maximizing else math.inf
    mark = "X" if maximizing else "O"
    for i, cell in enumerate(board):
        if cell != " ":
            continue
        board[i] = mark
        value = minimax(board, not maximizing, alpha, beta, prune)
        board[i] = " "
        if maximizing:
            best = max(best, value)
            alpha = max(alpha, best)
        else:
            best = min(best, value)
            beta = min(beta, best)
        if prune and beta <= alpha:
            break
    return best


def best_move(board, prune):
    best, move = -math.inf, None
    for i, cell in enumerate(board):
        if cell == " ":
            board[i] = "X"
            value = minimax(board, False, prune=prune)
            board[i] = " "
            if value > best:
                best, move = value, i
    return move


def display(board):
    cells = [str(i + 1) if v == " " else v for i, v in enumerate(board)]
    for row in range(3):
        print(" " + " | ".join(cells[row*3:row*3+3]))
        if row < 2:
            print("---+---+---")


def main():
    board = [" "] * 9
    mode = input("Choose AI: 1=Minimax, 2=Alpha-Beta [2]: ").strip() or "2"
    prune = mode != "1"
    print("You are O; AI is X. Enter positions 1-9.")
    while True:
        display(board)
        try:
            pos = int(input("Your move: ")) - 1
        except (ValueError, EOFError):
            print("Enter a number from 1 to 9.")
            continue
        if pos not in range(9) or board[pos] != " ":
            print("That square is unavailable.")
            continue
        board[pos] = "O"
        if score(board) is not None:
            break
        move = best_move(board, prune)
        board[move] = "X"
        print(f"AI chooses {move + 1}.")
        if score(board) is not None:
            break
    display(board)
    result = score(board)
    print("You win!" if result == -1 else "AI wins!" if result == 1 else "Draw.")


if __name__ == "__main__":
    main()
