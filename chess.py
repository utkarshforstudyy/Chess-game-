import tkinter as tk

BOARD_SIZE = 8
SQUARE_SIZE = 70

class Piece:
    def __init__(self, color):
        self.color = color

    def valid_move(self, board, start, end):
        return False


class Pawn(Piece):
    def valid_move(self, board, start, end):
        direction = -1 if self.color == "white" else 1
        sr, sc = start
        er, ec = end

        # forward 1
        if sc == ec and board[er][ec] is None:
            if er == sr + direction:
                return True

        # forward 2 first move
        if sc == ec and board[er][ec] is None:
            if (self.color == "white" and sr == 6) or (self.color == "black" and sr == 1):
                if er == sr + 2 * direction and board[sr + direction][sc] is None:
                    return True

        # capture
        if abs(sc - ec) == 1 and er == sr + direction:
            if board[er][ec] and board[er][ec].color != self.color:
                return True

        return False


class Rook(Piece):
    def valid_move(self, board, start, end):
        sr, sc = start
        er, ec = end

        if sr != er and sc != ec:
            return False

        step_r = 0 if sr == er else (1 if er > sr else -1)
        step_c = 0 if sc == ec else (1 if ec > sc else -1)

        r, c = sr + step_r, sc + step_c
        while (r, c) != (er, ec):
            if board[r][c]:
                return False
            r += step_r
            c += step_c

        return not board[er][ec] or board[er][ec].color != self.color


class Knight(Piece):
    def valid_move(self, board, start, end):
        sr, sc = start
        er, ec = end
        if (abs(sr-er), abs(sc-ec)) in [(2,1),(1,2)]:
            return not board[er][ec] or board[er][ec].color != self.color
        return False


class Bishop(Piece):
    def valid_move(self, board, start, end):
        sr, sc = start
        er, ec = end

        if abs(sr-er) != abs(sc-ec):
            return False

        step_r = 1 if er > sr else -1
        step_c = 1 if ec > sc else -1

        r, c = sr + step_r, sc + step_c
        while (r, c) != (er, ec):
            if board[r][c]:
                return False
            r += step_r
            c += step_c

        return not board[er][ec] or board[er][ec].color != self.color


class Queen(Piece):
    def valid_move(self, board, start, end):
        return Rook(self.color).valid_move(board, start, end) or \
               Bishop(self.color).valid_move(board, start, end)


class King(Piece):
    def valid_move(self, board, start, end):
        sr, sc = start
        er, ec = end
        if abs(sr-er) <= 1 and abs(sc-ec) <= 1:
            return not board[er][ec] or board[er][ec].color != self.color
        return False


class ChessGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chess - Tkinter")
        self.canvas = tk.Canvas(root, width=BOARD_SIZE*SQUARE_SIZE,
                                height=BOARD_SIZE*SQUARE_SIZE)
        self.canvas.pack()

        self.board = [[None for _ in range(8)] for _ in range(8)]
        self.turn = "white"
        self.selected = None

        self.setup_board()
        self.draw_board()
        self.canvas.bind("<Button-1>", self.click)

    def setup_board(self):
        for col in range(8):
            self.board[1][col] = Pawn("black")
            self.board[6][col] = Pawn("white")

        placement = [Rook, Knight, Bishop, Queen, King, Bishop, Knight, Rook]
        for col, piece in enumerate(placement):
            self.board[0][col] = piece("black")
            self.board[7][col] = piece("white")

    def draw_board(self):
        self.canvas.delete("all")
        for r in range(8):
            for c in range(8):
                x1 = c * SQUARE_SIZE
                y1 = r * SQUARE_SIZE
                x2 = x1 + SQUARE_SIZE
                y2 = y1 + SQUARE_SIZE

                color = "#f0d9b5" if (r+c)%2==0 else "#b58863"
                self.canvas.create_rectangle(x1,y1,x2,y2, fill=color)

                piece = self.board[r][c]
                if piece:
                    text = piece.__class__.__name__[0]
                    if piece.color == "black":
                        text = text.lower()
                    self.canvas.create_text(
                        x1+SQUARE_SIZE/2,
                        y1+SQUARE_SIZE/2,
                        text=text,
                        font=("Arial", 28)
                    )

    def click(self, event):
        row = event.y // SQUARE_SIZE
        col = event.x // SQUARE_SIZE

        if self.selected:
            sr, sc = self.selected
            piece = self.board[sr][sc]

            if piece and piece.color == self.turn:
                if piece.valid_move(self.board, (sr,sc), (row,col)):
                    self.board[row][col] = piece
                    self.board[sr][sc] = None
                    self.turn = "black" if self.turn == "white" else "white"

            self.selected = None
            self.draw_board()
        else:
            if self.board[row][col] and self.board[row][col].color == self.turn:
                self.selected = (row,col)


if __name__ == "__main__":
    root = tk.Tk()
    game = ChessGUI(root)
    root.mainloop()
