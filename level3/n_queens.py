def is_safe(board, row, col, n):
   
   
    for i in range(col):
        if board[row][i] == 1:
            return False
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

   
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 1:
            return False

    return True

def solve_n_queens_util(board, col, n):
    
    # Base case: If all queens are placed
    if col >= n:
        return True

   
    for i in range(n):
        if is_safe(board, i, col, n):
            # Place queen
            board[i][col] = 1

            # Recur to place rest of the queens
            if solve_n_queens_util(board, col + 1, n):
                return True

           
            board[i][col] = 0

   
    return False

def solve_n_queens(n):
    
    board = [[0 for _ in range(n)] for _ in range(n)]

    if not solve_n_queens_util(board, 0, n):
        print("Solution does not exist")
        return None

    return board

def print_board(board):
    
    for row in board:
        print(" ".join("Q" if cell == 1 else "." for cell in row))


if __name__ == "__main__":
    n = 4  
    solution = solve_n_queens(n)
    if solution:
        print(f"Solution for {n}-Queens problem:")
        print_board(solution)
