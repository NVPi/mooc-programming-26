def print_sudoku(sudoku: list):
    board = ""
    row_count = 0
    for item in sudoku:
        count = 0
        row_str = ""
        for i in item:
            if i == 0:
                cell = "_"
            else:
                cell = str(i)

            row_str += cell
            count += 1

            if count == 9:
                row_str += ""
            elif count == 3 or count == 6:
                row_str += "  "
            else:
                row_str += " "

        board += row_str + "\n"
        row_count += 1
        if row_count == 3 or row_count == 6:
            board += "\n"

    print(board)
    return board


def add_number(sudoku:list, row_no:int, column_no:int, number:int):
    sudoku[row_no][column_no] = number
    print_sudoku(sudoku)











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

    print_sudoku(sudoku)
    add_number(sudoku, 0, 0, 2)
    add_number(sudoku, 1, 2, 7)
    add_number(sudoku, 5, 7, 3)
    print()
    print("Three numbers added:")
    print()
    print_sudoku(sudoku)