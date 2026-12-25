def who_won(game_board: list):
    player_1 = 0
    player_2 = 0
    for row in game_board:
        for col in row:
            if col == 1:
                player_1 += 1
            elif col == 2:
                player_2 += 1
    if player_1 > player_2:
        return 1
    elif player_2 > player_1:
        return 2
    else:
        return 0





if __name__ == "__main__":
    who_won([[1, 2, 2, 2], [2, 1, 1, 1], [0, 2, 1, 0]])