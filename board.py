import cmd
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
import time

# import piece


'''
board_array = np.array([
						["\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0"],
						["\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1"],
						["\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0"],
						["\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1"],
						["\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0"],
						["\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1"],
						["\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0"],
						["\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1","\u25A0","\u25A1"]])
'''


class Board:
	# attributes
	# static maps of unicode chars
	piece_map = {"wk":"\u2654","wq":"\u2655","wr":"\u2656","wb":"\u2657","wh":"\u2658","wp":"\u2659",
					  	  "bk":"\u265A","bq":"\u265B","br":"\u265C","bb":"\u265D","bh":"\u265E","bp":"\u265F"}
	board_map = {"ws":"\u25A1","bs":"\u25A0"}
	# initialises an empty board
	empty_board_array = np.array([[".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."],
								  [".",".",".",".",".",".",".","."]])
	def __init__(self):
		self.board = pd.DataFrame(self.empty_board_array,index=list("87654321"),columns=list("ABCDEFGH"))
		# Track whether king/rooks have moved (for castling)
		self.has_moved = {"wk": False, "wrA": False, "wrH": False, "bk": False, "brA": False, "brH": False}
		# Track last move for en passant: (col, row_from, row_to, piece_key) or None
		self.last_move = None
		self.init_board()

	def show_board(self):
		dim = self.board.shape

	def board_def(self,c,i):
		if c == "A" or c == "C" or c == "E" or c == "G":
			if int(i)%2!=0:
				self.board.loc[i,c]=  self.board_map["bs"]
			if int(i)%2==0:
				self.board.loc[i,c]=  self.board_map["ws"]
		else:
			if int(i)%2==0:
				self.board.loc[i,c]=  self.board_map["bs"]
			if int(i)%2!=0:
				self.board.loc[i,c]=  self.board_map["ws"]

	def game_def(self,c,i):
		if i == "2":
			self.board.loc[i,c]=  self.piece_map["wp"]
		elif i == "7":
			self.board.loc[i,c]=  self.piece_map["bp"]
		elif i == "1" and (c == "A" or c == "H"):
			 	self.board.loc[i,c]=  self.piece_map["wr"]
		elif i == "1" and (c == "B" or c == "G"):
			 	self.board.loc[i,c]=  self.piece_map["wh"]
		elif i == "1" and (c == "C" or c == "F"):
			 	self.board.loc[i,c]=  self.piece_map["wb"]
		elif i == "1" and c == "D":
			 	self.board.loc[i,c]=  self.piece_map["wq"]
		elif i == "1" and c == "E":
			 	self.board.loc[i,c]=  self.piece_map["wk"]
		elif i == "8" and (c == "A" or c == "H"):
			 	self.board.loc[i,c]=  self.piece_map["br"]
		elif i == "8" and (c == "B" or c == "G"):
			 	self.board.loc[i,c]=  self.piece_map["bh"]
		elif i == "8" and (c == "C" or c == "F"):
			 	self.board.loc[i,c]=  self.piece_map["bb"]
		elif i == "8" and c == "D":
			 	self.board.loc[i,c]=  self.piece_map["bq"]
		elif i == "8" and c == "E":
			 	self.board.loc[i,c]=  self.piece_map["bk"]

	def init_board(self):
		_c = self.board.columns.values.tolist()
		_i = self.board.index.values.tolist()
		dim = self.board.shape

		for c in range(0, dim[0]):
			for i in range(0, dim[1]):
				self.board_def(_c[c],_i[i])
				self.game_def(_c[c],_i[i])

	def get_piece_key(self,c,i):
		piece_key = list(filter(lambda k: self.piece_map[k]==self.board[c][i],self.piece_map))
		return(piece_key)

	def scan_step(self,c1,c2,i1,i2,pk):
		_c = self.board.columns.values.tolist()
		_i = self.board.index.values.tolist()
		dim = self.board.shape

		for c in _c:
			for i in _i:
				#check square is on line of step
				l = (int(i)-int(i1))*(ord(c2)-ord(c1)) - (ord(c)-ord(c1))*(int(i2)-int(i1))
				#check point is bounded by move
				ib = (int(i1)<int(i)<int(i2)) or (int(i1)>int(i)>int(i2))
				cb = (ord(c1)<ord(c)<ord(c2)) or (ord(c1)>ord(c)>ord(c2))
				if l == 0 and (ib or cb) :
					p = self.get_piece_key(c,i)
					if len(p) != 0:
						return False
		return True


	# Special moves are missing add Pawn Promotion
	def piece_step(self,c1,i1,c2,i2,pk):
		if len(self.get_piece_key(c2,i2))==0:
			if pk == "bp":
				if ord(c1)-ord(c2)==0 and int(i1)-int(i2)==1:
					return True
				elif ord(c1)-ord(c2)==0 and int(i1)-int(i2)==2 and i1=="7":
					return True
			elif pk == "wp":
				if ord(c1)-ord(c2)==0 and int(i1)-int(i2)==-1:
					return True
				elif ord(c1)-ord(c2)==0 and int(i1)-int(i2)==-2 and i1=="2":
					return True
			elif pk[1] == "r":
				if ord(c1)-ord(c2)==0 or int(i1)-int(i2)==0:
					return True
			elif pk[1] == "b":
				if abs(ord(c1)-ord(c2)) == abs(int(i1)-int(i2)):
					return True
			elif pk[1] == "h":
				if abs(ord(c1)-ord(c2)) == 2 and abs(int(i1)-int(i2)) == 1:
					return True
				elif abs(ord(c1)-ord(c2)) == 1 and abs(int(i1)-int(i2)) == 2:
					return True
			elif pk[1] == "q":
				if abs(ord(c1)-ord(c2)) == abs(int(i1)-int(i2)) or ord(c1)-ord(c2)==0 or int(i1)-int(i2)==0 :
					return True
			elif pk[1] == "k":
				if abs(ord(c1)-ord(c2)) == 1 or abs(int(i1)-int(i2)) == 1:
					return True

	def piece_take(self,c1,i1,c2,i2,pk):
		if pk == "bp":
			if abs(ord(c1)-ord(c2))==1 and int(i1)-int(i2)==1:
				return True
		elif pk == "wp":
			if abs(ord(c1)-ord(c2))==1 and int(i1)-int(i2)==-1:
				return True
		elif pk[1] == "r":
			if ord(c1)-ord(c2)==0 or int(i1)-int(i2)==0:
				return True
		elif pk[1] == "b":
			if abs(ord(c1)-ord(c2)) == abs(int(i1)-int(i2)):
				return True
		elif pk[1] == "h":
			if abs(ord(c1)-ord(c2)) == 2 and abs(int(i1)-int(i2)) == 1:
				return True
			elif abs(ord(c1)-ord(c2)) == 1 and abs(int(i1)-int(i2)) == 2:
				return True
		elif pk[1] == "q":
			if abs(ord(c1)-ord(c2)) == abs(int(i1)-int(i2)) or ord(c1)-ord(c2)==0 or int(i1)-int(i2)==0 :
				return True
		elif pk[1] == "k":
			if abs(ord(c1)-ord(c2)) == 1 or abs(int(i1)-int(i2)) == 1:
				return True

	# Special moves: Castle and En Passant
	def special_moves(self,c1,i1,c2,i2,pk):
		# --- Castling ---
		if pk == "wk" and c1 == "E" and i1 == "1" and i2 == "1" and not self.has_moved["wk"]:
			# White king-side castle: E1 -> G1
			if c2 == "G" and not self.has_moved["wrH"]:
				# Check rook is there and path is clear
				if len(self.get_piece_key("H","1")) > 0 and self.get_piece_key("H","1")[0] == "wr":
					if len(self.get_piece_key("F","1")) == 0 and len(self.get_piece_key("G","1")) == 0:
						return "wk_castle"
			# White queen-side castle: E1 -> C1
			if c2 == "C" and not self.has_moved["wrA"]:
				if len(self.get_piece_key("A","1")) > 0 and self.get_piece_key("A","1")[0] == "wr":
					if len(self.get_piece_key("B","1")) == 0 and len(self.get_piece_key("C","1")) == 0 and len(self.get_piece_key("D","1")) == 0:
						return "wq_castle"
		if pk == "bk" and c1 == "E" and i1 == "8" and i2 == "8" and not self.has_moved["bk"]:
			# Black king-side castle: E8 -> G8
			if c2 == "G" and not self.has_moved["brH"]:
				if len(self.get_piece_key("H","8")) > 0 and self.get_piece_key("H","8")[0] == "br":
					if len(self.get_piece_key("F","8")) == 0 and len(self.get_piece_key("G","8")) == 0:
						return "bk_castle"
			# Black queen-side castle: E8 -> C8
			if c2 == "C" and not self.has_moved["brA"]:
				if len(self.get_piece_key("A","8")) > 0 and self.get_piece_key("A","8")[0] == "br":
					if len(self.get_piece_key("B","8")) == 0 and len(self.get_piece_key("C","8")) == 0 and len(self.get_piece_key("D","8")) == 0:
						return "bq_castle"
		# --- En Passant ---
		if pk == "wp" and self.last_move is not None:
			lm_c, lm_i1, lm_i2, lm_pk = self.last_move
			# White pawn captures en passant: must be on rank 5, enemy pawn just double-pushed to adjacent column
			if lm_pk == "bp" and i1 == "5" and lm_i1 == "7" and lm_i2 == "5" and abs(ord(c1)-ord(lm_c)) == 1:
				if c2 == lm_c and i2 == "6":
					return "w_en_passant"
		if pk == "bp" and self.last_move is not None:
			lm_c, lm_i1, lm_i2, lm_pk = self.last_move
			# Black pawn captures en passant: must be on rank 4, enemy pawn just double-pushed to adjacent column
			if lm_pk == "wp" and i1 == "4" and lm_i1 == "2" and lm_i2 == "4" and abs(ord(c1)-ord(lm_c)) == 1:
				if c2 == lm_c and i2 == "3":
					return "b_en_passant"
		return None


	def valid_square(self,c1,i1,c2,i2):
		# Check if indexes exist
		if not ( 'A' <= c1 <='H' and '1' <= i1 <= '8'):
			return False
		if not ( 'A' <= c2 <='H' and '1' <= i2 <= '8'):
			return False
		return True

	def valid_move(self,c1,i1,c2,i2,pk):
		# Check for special moves first (castling, en passant)
		sm = self.special_moves(c1,i1,c2,i2,pk)
		if sm is not None:
			return sm
		# check if square is empty
		p=self.get_piece_key(c2,i2)
		if len(p)==0:
			if pk[1] != "h" and self.scan_step(c1,c2,i1,i2,pk):
				return self.piece_step(c1,i1,c2,i2,pk)
			elif pk[1] == "h":
				return self.piece_step(c1,i1,c2,i2,pk)
		# implement take
		elif pk[0] != p[0][0]:
			if (pk[1] != "h" or pk[1] != "p") and self.scan_step(c1,c2,i1,i2,pk):
				return self.piece_take(c1,i1,c2,i2,pk)
			elif pk[1] == "h":
				return self.piece_step(c1,i1,c2,i2,pk)
		return False


	def move(self,c1,i1,c2,i2,p):
		if not self.valid_square(c1,i1,c2,i2):
			return False
		pk = self.get_piece_key(c1,i1)
		if len(pk) !=0 and pk[0][0] == p:
			vm = self.valid_move(c1,i1,c2,i2,pk[0])
			if vm:
				# Handle special moves
				if vm == "wk_castle":
					self.board["G"]["1"] = self.board["E"]["1"]
					self.board_def("E","1")
					self.board["F"]["1"] = self.board["H"]["1"]
					self.board_def("H","1")
					self.has_moved["wk"] = True
					self.has_moved["wrH"] = True
					self.last_move = None
					return True
				elif vm == "wq_castle":
					self.board["C"]["1"] = self.board["E"]["1"]
					self.board_def("E","1")
					self.board["D"]["1"] = self.board["A"]["1"]
					self.board_def("A","1")
					self.has_moved["wk"] = True
					self.has_moved["wrA"] = True
					self.last_move = None
					return True
				elif vm == "bk_castle":
					self.board["G"]["8"] = self.board["E"]["8"]
					self.board_def("E","8")
					self.board["F"]["8"] = self.board["H"]["8"]
					self.board_def("H","8")
					self.has_moved["bk"] = True
					self.has_moved["brH"] = True
					self.last_move = None
					return True
				elif vm == "bq_castle":
					self.board["C"]["8"] = self.board["E"]["8"]
					self.board_def("E","8")
					self.board["D"]["8"] = self.board["A"]["8"]
					self.board_def("A","8")
					self.has_moved["bk"] = True
					self.has_moved["brA"] = True
					self.last_move = None
					return True
				elif vm == "w_en_passant":
					self.board[c2][i2] = self.board[c1][i1]
					self.board_def(c1,i1)
					self.board_def(c2,"5")  # remove captured pawn
					self.last_move = None
					return True
				elif vm == "b_en_passant":
					self.board[c2][i2] = self.board[c1][i1]
					self.board_def(c1,i1)
					self.board_def(c2,"4")  # remove captured pawn
					self.last_move = None
					return True
				else:
					# Normal move
					self.board[c2][i2] = self.board[c1][i1]
					self.board_def(c1,i1)
					# Track king/rook movement for castling
					if pk[0] == "wk": self.has_moved["wk"] = True
					elif pk[0] == "bk": self.has_moved["bk"] = True
					elif pk[0] == "wr":
						if c1 == "A" and i1 == "1": self.has_moved["wrA"] = True
						elif c1 == "H" and i1 == "1": self.has_moved["wrH"] = True
					elif pk[0] == "br":
						if c1 == "A" and i1 == "8": self.has_moved["brA"] = True
						elif c1 == "H" and i1 == "8": self.has_moved["brH"] = True
					# Track last move for en passant
					if pk[0] in ("wp","bp") and abs(int(i1)-int(i2)) == 2:
						self.last_move = (c1, i1, i2, pk[0])
					else:
						self.last_move = None
					return True
		return False


# chess = Board()
# chess.init_game()
# chess.p()
