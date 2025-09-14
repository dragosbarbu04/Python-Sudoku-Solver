def print_board(board):
    # prints the board
    boardString = ""
    for i in range(9):
        for j in range(9):
            boardString += str(board[i][j]) + " "
            if (j+1)%3 == 0 and j != 0 and (j+1) != 9:
                boardString += "| "

            if j == 8:
                boardString += "\n"

            if j == 8 and (i+1)%3 == 0 and (i+1) != 9:
                boardString += "- - - - - - - - - - - \n"
    print(boardString)

def find_empty (board):
    # finds an empty cell and returns its position as a tuple
    for i in range (9):
        for j in range (9):
            if board[i][j] == 0:
                return i,j

def valid(board, pos, num):
    # whether a number is valid in that cell, returns a bool
    for i in range(9):
        if board[i][pos[1]] == num and (i, pos[1]) != pos:
            return False

    for j in range(9):
        if board[pos[0]][j] == num and (pos[0], j) != pos:
            return False

    start_i = pos[0] - pos[0] % 3 
    start_j = pos[1] - pos[1] % 3
    for i in range(3):
        for j in range(3):  
            if board[start_i + i][start_j + j] == num and (start_i + i, start_j + j) != pos:
                return False
    return True

def solve(board):
    # solves the Sudoku board via the backtracking algorithm
    empty = find_empty(board)
    if not empty: # no empty spots are left so the board is solved
        return True

    for nums in range(9):
        if valid(board, empty,nums+1):
            board[empty[0]][empty[1]] = nums+1

            if solve(board):
                return True
            board[empty[0]][empty[1]] = 0 # resetting cell
    return False

if __name__ == '__main__':
    board =  [
        [0, 0, 0, 0, 0, 0, 2, 0, 0],
        [0, 8, 0, 0, 0, 7, 0, 9, 0],
        [6, 0, 2, 0, 0, 0, 5, 0, 0],
        [0, 7, 0, 0, 6, 0, 0, 0, 0],
        [0, 0, 0, 9, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 2, 0, 0, 4, 0],
        [0, 0, 5, 0, 0, 0, 6, 0, 3],
        [0, 9, 0, 4, 0, 0, 0, 7, 0],
        [0, 0, 6, 0, 0, 0, 0, 0, 0]
    ]
    solve(board)
    print_board(board)