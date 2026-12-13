def is_safe(board, row, col, n):
    # Check column
    for i in range(row):
        if board[i][col] == 1:
            return False

    # Check left diagonal
    i = row - 1
    j = col - 1

    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        
        i -= 1
        j -= 1

    # Check right diagonal
    i = row - 1
    j = col + 1

    while i >= 0 and j < n:
        if board[i][j] == 1:
            return False
        
        i -= 1
        j += 1

    return True

def sol_n_queen(board, row, n):

    # Base condition
    if row == n:
        return True

    # Try every column
    for col in range(n):

        if is_safe(board, row, col, n):

            board[row][col] = 1

            if sol_n_queen(board, row + 1, n):
                return True

            # Backtracking
            board[row][col] = 0

    return False

# Main program
n = int(input("Enter the value of n: "))

board = [[0 for _ in range(n)] for _ in range(n)]

if sol_n_queen(board, 0, n):

    print("N-Queens in matrix:")

    for row in board:
        print(row)

else:
    print("Solution doesn't exist")