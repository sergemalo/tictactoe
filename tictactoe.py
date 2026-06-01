WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # cols
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def make_board():
    return [" "] * 9


def display(board):
    def cell(i):
        return board[i]

    print(f"\n {cell(0)} | {cell(1)} | {cell(2)}")
    print("---+---+---")
    print(f" {cell(3)} | {cell(4)} | {cell(5)}")
    print("---+---+---")
    print(f" {cell(6)} | {cell(7)} | {cell(8)}")
    print()


def display_numbered():
    print("\n 1 | 2 | 3")
    print("---+---+---")
    print(" 4 | 5 | 6")
    print("---+---+---")
    print(" 7 | 8 | 9\n")


def winner(board):
    for a, b, c in WINNING_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    return None


def is_draw(board):
    return all(cell != " " for cell in board) and winner(board) is None


def get_move(board, player):
    while True:
        raw = input(f"Player {player}, enter position (1-9): ").strip()
        if not raw.isdigit():
            print("Enter a number between 1 and 9.")
            continue
        pos = int(raw) - 1
        if not (0 <= pos <= 8):
            print("Enter a number between 1 and 9.")
            continue
        if board[pos] != " ":
            print("That position is already taken.")
            continue
        return pos


def play():
    print("=== Tic-Tac-Toe ===")
    print("Board positions:")
    display_numbered()

    board = make_board()
    players = ["X", "O"]
    turn = 0

    while True:
        player = players[turn % 2]
        display(board)
        pos = get_move(board, player)
        board[pos] = player

        w = winner(board)
        if w:
            display(board)
            print(f"Player {w} wins!")
            break
        if is_draw(board):
            display(board)
            print("It's a draw!")
            break

        turn += 1


def main():
    while True:
        play()
        again = input("Play again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            break
        print()


if __name__ == "__main__":
    main()
