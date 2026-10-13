board1 = [" 1 "," 2 "," 3 "," 4 "," 5 "," 6 "," 7 "," 8 "," 9 "]
board = [" - "," - "," - "," - "," - "," - "," - " ," - "," - "]
def display1():
    print(board1[0] + "|" + board1[1] + "|" + board1[2] )
    print(board1[3] + "|" + board1[4] + "|" + board1[5] )
    print(board1[6] + "|" + board1[7] + "|" + board1[8] )
def display():
    print(board[0] + "|" + board[1] + "|" + board[2] )
    print(board[3] + "|" + board[4] + "|" + board[5] )
    print(board[6] + "|" + board[7] + "|" + board[8] )

def check(board):
    p1 = "X";                   
    p2 = "O";

    if board[0] == board[1] == board[2] == p1 or board[0] == board[1] == board[2] == p2:
        return True
    elif board[3] == board[4] == board[5] == p1 or board[3] == board[4] == board[5] == p2:
        return True
    elif board[6] == board[7] == board[8] == p1 or board[6] == board[7] == board[8] == p2:
        return True
    elif board[0] == board[3] == board[6] == p1 or board[0] == board[3] == board[6] == p2:
        return True
    elif board[1] == board[4] == board[7] == p1 or board[1] == board[4] == board[7] == p2:
        return True
    elif board[2] == board[5] == board[8] == p1 or board[2] == board[5] == board[8] == p2:
        return True
    elif board[0] == board[4] == board[8] == p1 or board[0] == board[4] == board[8] == p2:
        return True
    elif board[2] == board[4] == board[6] == p1 or board[2] == board[4] == board[6] == p2:
        return True
    else:
        return False
    
def inp(board):
    x = int(input("Enter the position (1-9)"))
    if board[x-1] != " - ":
        print("Value exists, please enter a new value")
        return inp(board)
    else:
        return x
# display1()
display()

for i in range(9):
    if i % 2 == 0:
        x = inp(board)
        board[x-1] = " X "
        display()
        #print(i)
        if check(board):
            print("Wins!")
            break
    elif i % 2 != 0:
        x = inp(board)
        board[x-1] = " O "
        display()
        #print(i)
        if check(board):
            print("Wins!")
            break
if i == 8:
    print("Game Draw")
    
else:
    print("Game Over")
        