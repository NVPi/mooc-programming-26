def play_turn(game_board: list, x: int, y: int, piece):
    if x < 0 or x > 2 or y < 0 or y > 2:
        return False
    if piece in game_board[y][x]:
        return False
    elif piece not in game_board[y][x]:
        game_board[y][x] = piece
        return True
   
    
        
        
















if __name__ == "__main__":

    game_board = [["", "", ""], ["", "", ""], ["", "", ""]]
    print(play_turn(game_board, 1, 1, "0"))
    print(game_board)