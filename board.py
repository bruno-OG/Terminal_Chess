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

	# Special moves are missing add Castle and En Passant
	def special_moves(self,c1,i1,c2,i2,pk):
		print("Implement a check for castle and En Passant, here and add to valid move function")


	def valid_square(self,c1,i1,c2,i2):
		# Check if indexes exist
		if not ( 'A' <= c1 <='H' and '1' <= i1 <= '8'):
			return False
		if not ( 'A' <= c2 <='H' and '1' <= i2 <= '8'):
			return False
		return True

	def valid_move(self,c1,i1,c2,i2,pk):
		# check if square is empty
		print(c2,i2)
		p=self.get_piece_key(c2,i2)
		print(p)
		rt = self.scan_step(c1,c2,i1,i2,pk)
		if len(p)==0:
			if pk[1] != "h" and self.scan_step(c1,c2,i1,i2,pk):
				return self.piece_step(c1,i1,c2,i2,pk)
			elif pk[1] == "h":
				return self.piece_step(c1,i1,c2,i2,pk)
		# implement take
		elif pk[0] != p[0][0]:
			if (pk[1] != "h" or pk[1] != "p")and self.scan_step(c1,c2,i1,i2,pk):
				return self.piece_take(c1,i1,c2,i2,pk)
			elif pk[1] == "h":
				return self.piece_step(c1,i1,c2,i2,pk)
		return False


	def move(self,c1,i1,c2,i2,p):
		if not self.valid_square(c1,i1,c2,i2):
			return False
		pk = self.get_piece_key(c1,i1)
		if len(pk) !=0 and pk[0][0] == p and self.valid_move(c1,i1,c2,i2,pk[0]):
			self.board[c2][i2] = self.board[c1][i1]
			self.board_def(c1,i1)
			return True
		else:
			return False


# chess = Board()
# chess.init_game()
# chess.p()
