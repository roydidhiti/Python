# Object oriented analysis : Class - nouns, Methods - verbs, attributes - adjectives or nouns
# Attributes are two types - class attributes and instance attributes
# Class attributes are shared by all instances of the class, while instance attributes are unique to each instance.

import random

# create a class for player. There are two type of players - human and computer. Each player has a marker (X or O) and a method to get their move. Human player by default is X and computer player is O.

class Player:
    
    # initialize with marker which is by default human marker and is_human which is by default true. That meanes if we create a player without passing any argument, it will be a human player with. It let human draw the marker first. If we want to create a computer player, we can pass marker as "O" and is_human as false.
    
    def __init__(self, marker = "X", is_human = True):
        self._marker = marker
        self._is_human = is_human
    
    # make the marker and is_human as read only properties. That means we can access them but cannot modify them directly. 
    
    @property
    def marker(self):
        return self._marker
    
    @property
    def is_human(self):
        return self._is_human
    
    def get_human_move(self):
        move = input("Human Move (X) : ")
        return move
    
    def get_computer_move(self):
        row = random.choice([1,2,3])
        col = random.choice(["A", "B", "C"])
        move = str(row) + col
        print("Computer Move (O) : " + move)
        return move


    def get_player_move(self):
        if self._is_human:
            return self.get_human_move()
        else:
            return self.get_computer_move()

    
class Board:
    
    # define a constrain
    EMPTY = 0   # empty cell
    COLUMNS = {"A": 0, "B": 1, "C": 2}  # column mapping
    ROWS =(1, 2, 3)  # valid rows
    
    # Constructor
    def __init__(self, game_board = None):
        if game_board is None:
            # self.game_board = [[0,0,0],[0,0,0],[0,0,0]]
            self.game_board = [[self.EMPTY for _ in range(3)] for _ in range(3)]
        else:
            self.game_board = game_board
            
    # print the board in a nice format. The board is a 3x3 grid with rows and columns labeled. Empty cells are represented by 0, X and O are represented by their respective markers.
    def print_board(self):
        print("   A   B   C")
        for i, row in enumerate(self.game_board, start=1):
            print(i, end=" | ")
            for col in row:
                if col != Board.EMPTY:
                    print(col, end=" | ")
                else:
                    print(" ", end=" | ")
            print("\n  -------------")
            
    # submit a move to the board.
    def submit_move(self, move, player):
        if not self.is_move_valid(move):
            print("Invalid move. Please try again. Enter the row and column (e.g. 1A, 2B, 3C).")
            return False
        else:
            row_index = int(move[0]) - 1
            col_index = Board.COLUMNS[move[1]]
            
            value = self.game_board[row_index][col_index]
            if value == Board.EMPTY:
                self.game_board[row_index][col_index] = player.marker
                return True
            else:
                print("Cell is already occupied. Please try different cell.")
                return False
    
    # validate the move
    def is_move_valid(self, move):
        return (
            len(move) == 2 and
            int(move[0]) in Board.ROWS and
            move[1] in Board.COLUMNS
        )
        
    # check for winner
    def is_winner(self, player, row, col):
        if self.check_row(player, row):
            return True
        elif self.check_column(player, col):
            return True 
        elif self.check_diagonal(player):
            return True
        elif self.check_anti_diagonal(player):
            return True
        else:
            return False
    
    # check for row
    def check_row(self, player, row):
        row_index = int(row) - 1
        board_row = self.game_board[row_index]
        
        if board_row.count(player.marker) == 3:
            return True
        
        else:
            return False
    
    # check for column
    def check_column(self, player, col):
        col_index = Board.COLUMNS[col]
        total_marker = 0
        
        for i in range(3):
            if self.game_board[i][col_index] == player.marker:
                total_marker += 1
        
        if total_marker == 3:
            return True
        else:
            return False

    # chcek for diagonal
    def check_diagonal(self, player):
        total_marker = 0
        for i in range(3):
            if self.game_board[i][i] == player.marker:
                total_marker += 1
        if total_marker == 3:
            return True
        else:
            return False

    # chcek for anti diagonal
    def check_anti_diagonal(self, player):
        total_marker = 0
        for i in range(3):
            if self.game_board[i][2-i] == player.marker:
                total_marker += 1
        if total_marker == 3:
            return True
        else:
            return False


print(("*" * 30))
print("Welcome to Tic Tac Toe Game")
print(("*" * 30))

# create a instance of the Board class 
board = Board()
user = Player("X", True)
computer = Player("O", False) 
 
board.print_board()

while True:
    
    # Ask user to move
    move = user.get_player_move()
    # submit the move to the board
    board.submit_move(move, user)
    # print the board
    board.print_board()
    
    # check if the move is valid and if the user has won
    if board.is_move_valid(move) and board.is_winner(user, move[0], move[1]):
        print("Congratulations! You have won the game.")
        break
    
    # ask for computer move
    computer_move = computer.get_player_move()
    board.submit_move(computer_move, computer)
    board.print_board()
    
    # check if the computer has won
    if board.is_winner(computer, computer_move[0], computer_move[1]):
        print("Computer has won the game.")
        break
    