import random
board = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

def display_board():
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])


def human_move():
    while True:
        position = int(input("Enter a position (1-9): "))
        if position < 1 or position > 9:
            print("Invalid position. Please enter a number between 1 and 9.")
        else:
            index = position - 1

            if board[index]=="X" or board[index]=="O":
                print("Position already taken.")

            else: 
                board[index] = "X"
                break

def computer_move():
    available_positions = []    

    for index in range(9):
        if board[index] != "X" and board[index] != "O":
            available_positions.append(index)

    chosen_position = random.choice(available_positions)
    board[chosen_position] = "O"

def check_winner():
    if board[0] == board[1] and board[1] == board[2]: 
        return board[0]
    if board[3] == board[4] == board[5]:
        return board[3]
    if board[6] == board[7] == board[8]:
        return board[6]
    if board[0] == board[3] == board[6]:
        return board[0]
    if board[1] == board[4] == board[7]: 
        return board[1]
    if board[2] == board[5] == board[8]:
        return board[2]
    if board[0] == board[4] == board[8]:
        return board[0]
    if board[2] == board[4] == board[6]:
        return board[2]


    return None

def check_draw():
    for index in range(9):
        if board[index] != "X" and board[index] != "O":
            return False

    return True

def main():
    while True: 
        display_board()
        human_move()
        winner = check_winner()
        if winner:
            display_board()
            print(f"{winner} wins!")
            break
        if check_draw():
            display_board()
            print("It's a draw")
            break
        computer_move()
        winner = check_winner()
        if winner:
            display_board()
            print(f"{winner} wins!")
            break
        elif check_draw():
            display_board()
            print("It's a draw")
            break

main()
