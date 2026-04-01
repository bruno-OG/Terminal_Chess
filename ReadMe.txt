So Exercise 2 is ungraded:

Task 1 :
 - Implement Castle and En passent moves into the special_moves function and add the relevant check into the valid_moves function.
 - Hint for castle : look at the given move (square1 to square2) in coordinates and get the pice key,
    if b/w castle then allow specific combinations allowed.

Task 2 :
 - Implement the checkmate function to end the game, test by giving the 3_move_cm_gc.txt file as an argument,
     which will put black into checkmate in 3 moves.
 - Hint : Loop mover all the squares and test each squares pice for any valid moves.
    If no valid moves are found then the game is in checkmate.
 - Bonus : Implement stalemate and tie scenarios.

 Task 3 :
 - Make the input detection more robust to handle invalid inputs without crashing, e.g. empty lines.
 - Move the Chess class from the main script into its own file and import/call it from the main driving script.
