import cmd
import os
import time
import sys
import pandas as pd

import board

class Chess(board.Board):
	# game state variables
	flag_p = "p"
	flag_g = True
	turn = 0
	wk = "E1"
	bk = "E8"
	game_card_flag = False
	gc = pd.DataFrame()
	# constructor
	def __init_(self):
		self.board = super.__init__()

	# terminal based game visualiser
	def board_viewer(self):
		os.system("clear") # os.system("cls") # windows
		print("Turn: ", self.turn)
		print(self.board)

	def game_type_sel(self):
		self.flag_p = input("Select p for p1 vs p2 or c for p1 vs AI: ")

	# add checkmate function <------------------------------------------------------
	def check_mate(self):

		return False

	## call in checkmate function
	def get_legal_moves(self):
		lm = []
		return lm

	# turn loop
	def turn_loop(self, turn, player, P):
		while turn == True:
			if self.pi == "end":
				self.flag_g = False
				turn = False
			elif self.move(self.pi[0], self.pi[1], self.pi[3], self.pi[4],player[P]):
				turn = False
			else:
				self.board_viewer()
				self.pi = input(P+" please enter a valid move: ")


	# loop taking player input,  add input check so it doesn't crash
	def player_loop(self,P):
		turn = True
		player = {"P1":"w", "P2":"b"}
		if self.game_card_flag == True:
			# if end cmd given then update game state
			if self.gc[1][self.turn] == "end" :
				self.flag_g == False, turn == False
				self.pi = self.gc[1][self.turn]
			# else get move
			elif turn != False :
				self.pi = self.gc[1][self.turn]+" "+self.gc[2][self.turn]
			self.turn_loop(turn, player, P)
		else:
			self.pi = input(P+" move: ")
			if self.pi == "end" : self.flag_g == False, turn == False
			self.turn_loop(turn, player, P)

	# loop for the main game
	def game_loop(self):
		P = "P1"
		os.system("clear")
		print("Game initialised!")
		print("To make a move type: A2 A3")
		print("To end the game type: end")
		time.sleep(3)
		if self.flag_p == "p":
			while self.flag_g == True:
				if self.turn%2 == 1:
					P = "P2"
				else:
					P = "P1"
				self.board_viewer()
				self.player_loop(P)
				self.board_viewer()
				if self.check_mate() == True:
					self.flag_g == False

				self.turn += 1
			print("Game over!")
		#elif self.game_card_flag == True:



	def read_game_card(self,file):
		self.game_card_flag = True
		self.gc = pd.read_csv(file, header=None, delimiter = ' ')
		self.flag_p = 'p'


# Main runtime section

# Initialise chess game
chess_game = Chess()

# Check if game card is passed as argument
if len( sys.argv ) > 1:
	# Check if file path exists
	if (os.path.isfile(sys.argv[1])):
		chess_game.read_game_card(sys.argv[1])
	else:
		print("File doesn't exist:")
		print(sys.argv[1])
		exit()

# chess_game.game_type_sel()
chess_game.game_loop()
