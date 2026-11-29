board = [
         [0, 0, 0],
         [0, 0, 0],
         [0, 0, 0]
        ]
turn = True
movecounter = 0

def check_board(row, col):
    print()
    row = row - 1
    col = col - 1
    global board
    global turn
    global movecounter
    if turn:
        board[col][row] = 1
    else:
        board[col][row] = 2

    turn = not turn
    movecounter += 1
    check_win()


def displayboard():
    print()
    global board
    for col in board:
        for row in col:
            match row:
                case 0:
                    print("_", end="")
                case 1:
                    print("X", end="")
                case 2:
                    print("O", end="")
            print(" ", end="")
        print()

def check_validity(row, col):
    print()
    row = row - 1
    col = col - 1
    global board
    if board[col][row] != 0:
        print("Invalid move")
        displayboard()
        return False
    else:
        return True

def check_draw():
    global board
    global turn
    global movecounter
    for collum in range(3):
        for row in range(3):
            if board[collum][row] == 0:
                if turn:
                    board[collum][row] = 1
                else:
                    board[collum][row] = 2
    movecounter += 1
    return 0

def check_win():
    print()
    global board
    global movecounter

    if movecounter == 8:
        check_draw()

    #checking row
    for row in board:
        if row == [1, 1, 1]:
            print("Player X wins!")
        if row == [2, 2, 2]:
            print("Player O wins!")

    #checking col
    for col in range(3):
        if board[0][col] == board[1][col] == board[2][col]:
            if board[0][col] == 1:
                print("Player X wins!")
                return 0
            if board[0][col] == 2:
                print("Player O wins!")
                return 0

    #checking diagonals
    if board[0][0] == board[1][1] == board[2][2]:
        if board[0][0] == 1:
            print("Player X wins!")
            return 0
        if board[0][0] == 2:
            print("Player O wins!")
            return 0
    if board[0][2] == board[1][1] == board[2][0]:
        if board[0][2] == 1:
            print("Player X wins!")
            return 0
        if board[0][2] == 2:
            print("Player O wins!")
            return 0

    if movecounter == 9:
        print("It's a tie!")
        return 0

    play()

def play():
    global board
    rowMove = 0
    colMove = 0
    valid = False

    displayboard()

    while not valid:
        print("Where do you want to play?")

        print("write row:", end="")
        rowMove = int(input())

        print("write column:", end="")
        colMove = int(input())

        print()

        valid = check_validity(rowMove, colMove)

    check_board(rowMove, colMove)

play()
displayboard()
