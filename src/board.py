class chess:
    def __init__(self):
      self.grid = [
            ["bR", "bN", "bB", "bQ", "bK", "bB", "bN", "bR"],
            ["bP", "bP", "bP", "bP", "bP", "bP", "bP", "bP"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["--", "--", "--", "--", "--", "--", "--", "--"],
            ["wP", "wP", "wP", "wP", "wP", "wP", "wP", "wP"],
            ["wR", "wN", "wB", "wQ", "wK", "wB", "wN", "wR"],
        ]
      self.white_to_move=True
    def make_move(self,start,end):
       r1,c1=start
       r2,c2=end
       piece=self.grid[r1][c1]
       captured=self.grid[r2][c2]
       self.grid[r2][c2]=piece
       self.grid[r1][c1]="--"
       self.white_to_move=not self.white_to_move
       return captured!="--"
    