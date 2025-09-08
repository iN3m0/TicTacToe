
GREEN = '\033[32m'
RESET = '\033[0m'

theBoard = {'7':' ', '8':' ', '9':' ',
            '4':' ', '5':' ', '6':' ',
            '1':' ', '2':' ', '3':' '}

def printBoard(board):
    print(board['7'] + '|' + board['8'] + '|' + board['9'])
    print('-+-+-')
    print(board['4'] + '|' + board['5'] + '|' + board['6'])
    print('-+-+-')
    print(board['1'] + '|' + board['2'] + '|' + board['3'])
    
def game():

    turn = 'X'
    count = 0

    for i in range(10):
        printBoard(theBoard)
        move = input("It's your turn " + turn + ". Move to which space?: " )

        if theBoard[move] == ' ':
            theBoard[move] = turn
            count += 1

        else:
            print("That place is already filled. Move to which place?: ")
            continue
        
        if theBoard['7'] == theBoard['8'] == theBoard['9'] != ' ': # Horizontal Top
            theBoard['7'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['8'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['9'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['4'] == theBoard['5'] == theBoard['6'] != ' ': # Horizontal Mid
            theBoard['4'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['5'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['6'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['1'] == theBoard['2'] == theBoard['3'] != ' ': # Horizontal Bot
            theBoard['1'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['2'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['3'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['7'] == theBoard['4'] == theBoard['1'] != ' ': # Vertical Left
            theBoard['7'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['4'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['1'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['8'] == theBoard['5'] == theBoard['2'] != ' ': # Vertical Mid
            theBoard['8'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['5'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['2'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['9'] == theBoard['6'] == theBoard['3'] != ' ': # Vertical Right
            theBoard['9'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['6'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['3'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['7'] == theBoard['5'] == theBoard['3'] != ' ': # Diagonal
            theBoard['7'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['5'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['3'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        elif theBoard['9'] == theBoard['5'] == theBoard['1'] != ' ': # Diagonal
            theBoard['9'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['5'] = f'{GREEN}' +turn + f'{RESET}'; theBoard['1'] = f'{GREEN}' +turn + f'{RESET}'
            printBoard(theBoard)
            print("\n----Game Over----")                
            print("      " + turn + " won     ")
            break

        if count == 9:
            print("\n----Game Over----")                
            print("  It's a Tie  ")
        
        if turn == 'X':
            turn = 'O'
        else:
            turn = 'X'

        board_keys = []

        for key in theBoard:
            board_keys.append(key)
    
    restart = input("Do want to play Again?(y/n): ")

    if restart == "y" or restart == "Y":  
        for key in board_keys:
            theBoard[key] = " "
    elif restart == "n" or restart == "N":
        return

    game()

if __name__ == '__main__':
    game()    

