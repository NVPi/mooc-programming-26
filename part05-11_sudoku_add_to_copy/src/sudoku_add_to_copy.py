
def print_sudoku(sudoku: list):
    board = ""
    count = 0
    for item in sudoku:
        for i in item:
                board += "_ "
        board += "\n"
    print(board)
    return board


def copy_and_add(sudoku: list, row_no: int, column_no: int, number: int):
    new_sudoku = []
    for item in sudoku:
        new_row = []
        for i in item:
            new_row.append(i)
        new_sudoku.append(new_row)

    new_sudoku[row_no][column_no] = number
    return new_sudoku






if __name__ == "__main__":
    sudoku  = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]]

    grid_copy = copy_and_add(sudoku, 0, 0, 6)
    print("Original:")
    print_sudoku(sudoku)
    print()
    print("Copy:")
    print_sudoku(grid_copy)