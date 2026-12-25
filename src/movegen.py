KNIGHT_OFFSET=[(-2,-1),(-2,1),(2,-1),(2,1),(-1,-2),(-1,2),(1,-2),(1,2)]
KING_OFFSET=[(0,1),(0,-1),(1,0),(-1,0),(1,1),(-1,-1),(1,-1),(-1,1)]
ROOK_DIRS = [(-1, 0), (1, 0), (0, -1), (0, 1)]
BISHOP_DIRS = [(-1, -1), (-1, 1), (1, -1), (1, 1)]

def in_bounds(r, c):
    return 0 <= r < 8 and 0 <= c < 8
def get_piece_moves(board, r, c):
    piece = board.grid[r][c]
    if piece == "--":
        return []

    color, kind = piece[0], piece[1]
    moves = []

    if kind == "N":
        for dr, dc in KNIGHT_OFFSET:
            nr, nc = r + dr, c + dc
            if in_bounds(nr, nc) and board.grid[nr][nc][0] != color:
                moves.append((nr,nc))
            else:
                continue

    elif kind == "K":
        # TODO: Loop through KING_OFFSET and append valid (nr, nc) squares
        for dr,dc in KING_OFFSET:
            nr,nc=r+dr,c+dc
            if in_bounds(nr, nc) and board.grid[nr][nc][0] != color:
                moves.append((nr,nc))
            else:
                continue
    elif kind in ("R", "B", "Q"):
        if kind == "R":
            directions = ROOK_DIRS
        elif kind == "B":
            directions = BISHOP_DIRS
        else:
            directions = ROOK_DIRS + BISHOP_DIRS

        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            while in_bounds(nr, nc):
                target = board.grid[nr][nc]
                # TODO 1: If target is empty ("--"), append (nr, nc)
                if board.grid[nr][nc][0] !="b" and board.grid[nr][nc][0]!="w":
                    moves.append((nr,nc))

                # TODO 2: Else if target is an enemy piece, append (nr, nc) and break
                elif board.grid[nr][nc][0] !=color:
                    moves.append((nr,nc))
                    break
                # TODO 3: Else (friendly piece), just break
                else :
                    break
                nr += dr
                nc += dc
    elif kind in 
    return moves