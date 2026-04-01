import os
import time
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
		if not self.game_card_flag:
			os.system("clear") # os.system("cls") # windows
		print("Turn: ", self.turn)
		print(self.board)

	def game_type_sel(self):
		self.flag_p = input("Select p for p1 vs p2 or c for p1 vs AI: ")

	# Check if a player's king is in check
	def is_in_check(self, color):
		# Find the king's position
		king_pos = None
		_c = self.board.columns.values.tolist()
		_i = self.board.index.values.tolist()
		king_key = color + "k"
		for c in _c:
			for i in _i:
				pk = self.get_piece_key(c,i)
				if len(pk) > 0 and pk[0] == king_key:
					king_pos = (c, i)
					break
			if king_pos:
				break
		if king_pos is None:
			return True  # king captured = in check
		# Check if any enemy piece can move to the king's square
		enemy = "b" if color == "w" else "w"
		kc, ki = king_pos
		for c in _c:
			for i in _i:
				pk = self.get_piece_key(c,i)
				if len(pk) > 0 and pk[0][0] == enemy:
					if self.valid_move(c,i,kc,ki,pk[0]) not in (False, None):
						return True
		return False

	# Get all legal moves for a player
	def get_legal_moves(self, color):
		lm = []
		_c = self.board.columns.values.tolist()
		_i = self.board.index.values.tolist()
		for c1 in _c:
			for i1 in _i:
				pk = self.get_piece_key(c1,i1)
				if len(pk) > 0 and pk[0][0] == color:
					for c2 in _c:
						for i2 in _i:
							if c1 == c2 and i1 == i2:
								continue
							vm = self.valid_move(c1,i1,c2,i2,pk[0])
							if vm not in (False, None):
								# Try the move and see if it leaves king in check
								saved_src = self.board[c1][i1]
								saved_dst = self.board[c2][i2]
								saved_last = self.last_move
								saved_moved = dict(self.has_moved)
								# Simulate
								self.board[c2][i2] = self.board[c1][i1]
								self.board_def(c1,i1)
								if not self.is_in_check(color):
									lm.append((c1,i1,c2,i2))
								# Undo
								self.board[c1][i1] = saved_src
								self.board[c2][i2] = saved_dst
								self.last_move = saved_last
								self.has_moved = saved_moved
		return lm

	# Check for checkmate or stalemate
	def check_mate(self):
		# turn is incremented AFTER check_mate, so: even turn = P1 just moved = check black
		if self.turn % 2 == 0:
			defender = "b"
		else:
			defender = "w"

		legal = self.get_legal_moves(defender)
		if len(legal) == 0:
			if self.is_in_check(defender):
				print("Checkmate! " + ("P1" if defender == "b" else "P2") + " wins!")
			else:
				print("Stalemate! The game is a draw.")
			return True
		return False

	# Validate and parse input, returns (c1, i1, c2, i2) or None
	def parse_input(self, raw):
		if raw is None:
			return None
		raw = raw.strip().upper()
		if raw == "END":
			return "end"
		parts = raw.split()
		if len(parts) != 2:
			return None
		sq1, sq2 = parts[0], parts[1]
		if len(sq1) != 2 or len(sq2) != 2:
			return None
		c1, i1 = sq1[0], sq1[1]
		c2, i2 = sq2[0], sq2[1]
		if not ('A' <= c1 <= 'H' and '1' <= i1 <= '8'):
			return None
		if not ('A' <= c2 <= 'H' and '1' <= i2 <= '8'):
			return None
		return (c1, i1, c2, i2)

	# turn loop
	def turn_loop(self, turn, player, P):
		while turn == True:
			parsed = self.parse_input(self.pi)
			if parsed == "end":
				self.flag_g = False
				turn = False
			elif parsed is None:
				self.board_viewer()
				self.pi = input(P+" please enter a valid move (e.g. A2 A3): ")
			elif self.move(parsed[0], parsed[1], parsed[2], parsed[3], player[P]):
				turn = False
			else:
				self.board_viewer()
				self.pi = input(P+" please enter a valid move: ")


	# loop taking player input with robust input handling
	def player_loop(self,P):
		turn = True
		player = {"P1":"w", "P2":"b"}
		if self.game_card_flag == True:
			# Check if we've run out of game card moves
			if self.turn >= len(self.gc):
				self.flag_g = False
				return
			# if end cmd given then update game state
			if self.gc[1][self.turn] == "end" :
				self.flag_g = False; turn = False
				self.pi = self.gc[1][self.turn]
			# else get move
			elif turn != False :
				self.pi = self.gc[1][self.turn]+" "+self.gc[2][self.turn]
			self.turn_loop(turn, player, P)
		else:
			self.pi = input(P+" move: ")
			if self.pi.strip().lower() == "end" : self.flag_g = False; turn = False
			self.turn_loop(turn, player, P)

	# loop for the main game
	def game_loop(self):
		P = "P1"
		if not self.game_card_flag:
			os.system("clear")
		print("Game initialised!")
		print("To make a move type: A2 A3")
		print("To end the game type: end")
		if not self.game_card_flag:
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
					self.flag_g = False

				self.turn += 1
			print("Game over!")


	def read_game_card(self,file):
		self.game_card_flag = True
		self.gc = pd.read_csv(file, header=None, delimiter = ' ')
		self.flag_p = 'p'
