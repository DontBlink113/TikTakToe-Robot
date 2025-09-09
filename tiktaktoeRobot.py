import random
# X = robot, O = opponent, N = empty

class tiktaktoeRobot():
        
    
    '''
    Constructor for tiktaktoeRobot

    Input Parameters: double learningRate
    '''
    def __init__(self, rate):
        self.values = dict()#Map of all possible board states and their values
        self.learningRate = rate 
        self.numberOfTurns = 0
        pass
    

    '''
    Calculates the initial value of one board state based on a board
    
    Input Parameters: string board
    Output Parameters: int value
    '''
    def calculateInitialValue(self, board, tieValue):
        
        if(len(board) != 9): return 1
        
        #horizontal wins, check squares in the center column
        for i in range(1, 8, 3):
            if board[i] == board[i+1] == board[i-1]:            
                if board[i] == 'X':
                    return 1
                elif board[i] == 'O':
                    return 0.5
                else:
                    continue
        
        #Vertical wins, check squares in the center row

        for i in range(3, 6, 1):
            if board[i] == board[i-3] == board[i+3]:
                if board[i] == "X":
                    return 1
                elif board[i] == 'O':
                    return 0
                else:
                    continue

        #Diagonal win, check diagonal
        if board[0] == board[4] == board[8]:
            if board[0] == "X":
                return 1
            if board[0] == 'O':
                return 0   
        elif board[2] == board[4] == board[6]:
            if board[2] == "X":
                return 1
            if board[2] == 'O':
                return 0
        return 0.5
                
    '''
    For every board state, initialize its values to 0, 0.5, or 1. Add its value
    to dict values

    Input Parameters: string board
    Output Parameters: None
    '''
    def calculateInitialValues(self, board):
        if(len(board) == 9):
            value = self.calculateInitialValue(board, 0.5)
            self.values[board] = value
        else:
            self.calculateInitialValues(board + "X")
            self.calculateInitialValues(board + "O")
            self.calculateInitialValues(board + "N")
            



    '''
    Takes as input a player and a board, and returns the board that occurs
    when the player makes an optimized move based on the minimax algorithm
    
    Input Parameters: string player, string board
    Output Parameters: int value
    '''
    def getValueMiniMax(self, player, board):
        
        #Base case: test if the game is over. If it is, return the value of the board.
        value = self.calculateInitialValue(board, 0.5)
        if value == 1 or value == 0: return value
        if "N" not in board: return 0
        
        #Recursive case: loop through each available move and pick the best based on if the player is X or O
        currentPlayer = player
        options = []
        for i in range(len(board)):
            if board[i] == "N":
                newBoard = board[:i] + currentPlayer + board[i+1:]
                if(currentPlayer == "X"):
                    nextPlayer = "O"
                else:
                    nextPlayer = "X"
                value = self.getValueMiniMax(nextPlayer, newBoard)
                options.append(value)
        if currentPlayer == "X":
            return max(options) #Returns the highest value represented in options
        else:
            return min(options) #Returns the lowest value represented in options
        
        
    '''
    This method uses the minimax algorithm to pick the most optimal 
    move given a tiktaktoe board. It is flawless. 
    
    Input Parameters: string player, string board
    Output Parameters: string 
    
    '''
    def pickMoveMiniMax(self, player, board):
        options = dict()
        currentPlayer = player
        for i in range(len(board)):
            if board[i] == "N":
                newBoard = board[:i] + currentPlayer + board[i+1:]
                if(currentPlayer == "X"):
                    nextPlayer = "O"
                else:
                    nextPlayer = "X"
                options[newBoard] = self.getValueMiniMax(nextPlayer, newBoard)
        if player == "X":
            return max(options, key = options.get) #Returns the highest value board represented in options
        else:
            return min(options, key = options.get) #Returns the lowest value board represented in options

    '''
    Takes as input a player and a board, and returns the board that occurs
    when the player makes a random move
    
    Input Parameters: string player, string board
    Output Parameters: string board
    '''
    def pickMoveRandom(self, player, board):
        options = []
        for i in range(len(board)):
            if board[i] == "N":
                options.append(i)
        moveIndex = random.choice(options)
        newBoard = board[:moveIndex] + player + board[moveIndex+1:]
        return newBoard

    '''
    Takes as input a player and a board, and returns the board that occurs
    when the player makes a move based the initialized values
    
    input Parameters: string board, string player
    output Parameters: string board
    '''
    def pickMoveValues(self, player, board):
        options = dict()
        for i in range(len(board)):
            if board[i] == "N":
                newBoard = board[:i] + player + board[i+1:]
                options[newBoard] = self.values[newBoard]
        if player == "X":
            return max(options, key = options.get) #Returns the highest value board represented in values
        else:
            return min(options, key = options.get) #Returns the lowest value board represented in values
        

    '''
    Updates the value of a board based on the value of the next board.

    Input Parameters: string prevBoard, string current Board
    output Parameters: None
    '''
    def updateValue(self, prevBoard, currentBoard):
        self.values[prevBoard] = self.values[prevBoard] + self.learningRate * (self.values[currentBoard] - self.values[prevBoard])

    '''
    Model plays a game against an opponent, updating its values based on the success of each move

    input Parameters: int randomMoveRate, string opponentMode, string board, string player
    Output Parameters: int result (0 = win, 0.5 = tie, 1 = lose)
    '''
    def trainValuesGame(self, playerRandomRate, opponentRandomRate, opponentMode, player, board):
        #Base case
        value = self.calculateInitialValue(board, 0.5)
        if value == 1 or value == 0: return value
        elif "N" not in board: return 0.5
        
        self.numberOfTurns += 1
        #Recursive case
        if player == "O":
            updateBoard = True
            if opponentMode == "random":
                newBoard = self.pickMoveRandom(player, board)
            if opponentMode == "optimized":
                if self.numberOfTurns % opponentRandomRate == 3: #Offset slightly from player 
                    newBoard = self.pickMoveRandom(player, board)
                else: newBoard = self.pickMoveMiniMax(player, board)
            if opponentMode == "mix":
                frequencyOfRandomOpponnet = 2
                if self.numberOfTurns % frequencyOfRandomOpponnet == 0:
                    newBoard = self.pickMoveRandom(player, board)
                else: newBoard = self.pickMoveMiniMax(player, board)
        if player == "X":
            if self.numberOfTurns % playerRandomRate == 0:
                updateBoard = False
                newBoard = self.pickMoveRandom(player, board)
            else:
                newBoard = self.pickMoveValues(player, board)
                updateBoard = True
        nextPlayer = "O" if player == "X" else "X"
        winner = self.trainValuesGame(playerRandomRate, opponentRandomRate, opponentMode, nextPlayer, newBoard)
        if updateBoard: self.updateValue(board, newBoard)
        return winner



    '''
    Used to Test the Effectiveness of a tiktaktoe robot
    
    Input Parameters: string opponent (random or optimized)
    Output Parameters: int result (0 for lose, 0.5 for tie, 1 for win)
    '''
    
    def checkWinner(self, board):
        if self.calculateInitialValue(board, 0.5) == 1:
            print("Robot wins!")
            return 0
        if self.calculateInitialValue(board, 0.5) == 0:
            print("Opponent wins!")
            return 1
        if "N" not in board:
            print("Tie!")
            return 0.5
        else:
            return -1

    '''
    Used to test the effectiveness of a tiktaktoeRobot model. It plays a game against
    an opponent and then returns the result. 
    
    Input Parameters: String playerMode (either minimax or values) String opponentMode (either random or optimized)
    Output parameters: int result (0 for lose, 0.0 for tie, 1 for win)
    
    '''
    def playGameTest(self, playerMode, opponentMode):
        board = "NNNNNNNNN"
        firstPlayer = random.randrange(0, 2)
        if(firstPlayer == 1):
            if opponentMode == "optimized":
                board = self.pickMoveMiniMax("O", board)
            else:
                board = self.pickMoveRandom("O", board)
        while(True):
            #Base Case
            result = self.checkWinner(board)
            if result != -1: return result
            
            #Player Moves
            if playerMode == "minimax":
                board = self.pickMoveMiniMax("X", board)
            else:
                board = self.pickMoveValues("X", board)
            
            #Base Case
            result = self.checkWinner(board)
            if result != -1: return result
            
            #Opponent Moves
            if opponentMode == "optimized":
                board = self.pickMoveMiniMax("O", board)
            else:
                board = self.pickMoveRandom("O", board)


steve = tiktaktoeRobot(0.01)
numTrials = 200

steve.calculateInitialValues("")
playerRandomRate = 10
opponentRandomRate = 5
player = "X"
for i in range(numTrials):
    if i == numTrials/2: player = "O"
    winner = steve.trainValuesGame(playerRandomRate, opponentRandomRate, "optimized", player , "NNNNNNNNN")
    print(winner)



winCount = 0
loseCount = 0
tieCount = 0
for i in range(numTrials):
    result = steve.playGameTest("values", "optimized")
    if result == 0:
        winCount += 1
    elif result == 1:
        loseCount += 1
    else:
        tieCount += 1

print(winCount, loseCount, tieCount)


winCount = 0
loseCount = 0
tieCount = 0
for i in range(numTrials):
    result = steve.playGameTest("values", "random")
    if result == 0:
        winCount += 1
    elif result == 1:
        loseCount += 1
    else:
        tieCount += 1

print(winCount, loseCount, tieCount)



