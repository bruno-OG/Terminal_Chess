import os
import sys

from chess import Chess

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
