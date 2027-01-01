"""
Simple GUI version of Tic-Tac-Toe using tkinter (comes with Python).
Run with:  python gui_game.py
The game logic is the same file used by the CLI: tictactoe_logic.py
"""
import tkinter as tk
from tictactoe_logic import (new_board, make_move, ai_move, winner,
                             is_draw, HUMAN, AI, EMPTY)


class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        root.title("Tic-Tac-Toe vs AI")
        root.geometry("420x480")          # starting size
        root.minsize(300, 340)            # don't let it get too small

        self.board = new_board()
        self.human_turn = True
        self.buttons = []

        self.status = tk.Label(root, text="", font=("Arial", 16))
        self.status.grid(row=0, column=0, columnspan=3, pady=8)

        # Let the 3 columns and 3 button rows share extra space
        for c in range(3):
            root.columnconfigure(c, weight=1)
        for r in range(1, 4):
            root.rowconfigure(r, weight=1)

        # Create the 9 cell buttons; sticky="nsew" makes them fill their cell
        for i in range(9):
            btn = tk.Button(root, text=" ", font=("Arial", 40),
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=1 + i // 3, column=i % 3, padx=3, pady=3, sticky="nsew")
            self.buttons.append(btn)

        tk.Button(root, text="New Game", font=("Arial", 12),
                  command=self.new_game).grid(row=4, column=0, columnspan=3, pady=8)

        self.new_game()

    def new_game(self):
        self.board = new_board()
        self.human_turn = True
        for btn in self.buttons:
            btn.config(text=" ", state=tk.NORMAL)
        self.status.config(text="Your turn (X)")

    def on_click(self, index):
        # Ignore clicks while the AI is moving or after the game is over
        if not self.human_turn:
            return
        if self.board[index] != EMPTY:
            self.status.config(text="That cell is taken. Choose an empty cell.")
            return

        self.board = make_move(self.board, index, HUMAN)
        self.buttons[index].config(text=HUMAN)

        if self.check_end():
            return

        self.human_turn = False
        self.status.config(text="AI is thinking...")
        self.root.after(400, self.ai_turn)   # short pause so it feels natural

    def ai_turn(self):
        move = ai_move(self.board)
        self.board = make_move(self.board, move, AI)
        self.buttons[move].config(text=AI)

        if self.check_end():
            return

        self.human_turn = True
        self.status.config(text="Your turn (X)")

    def check_end(self):
        """If the game is over, show the result and disable the board."""
        w = winner(self.board)
        if w == HUMAN:
            self.status.config(text="You win!")
        elif w == AI:
            self.status.config(text="The AI wins!")
        elif is_draw(self.board):
            self.status.config(text="It's a draw!")
        else:
            return False

        self.human_turn = False
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)
        return True


if __name__ == "__main__":
    root = tk.Tk()
    TicTacToeGUI(root)
    root.mainloop()
