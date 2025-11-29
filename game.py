import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")
        self.current_player = "X"
        self.board = [None] * 9
        self.buttons = []
        self.score = {"X": 0, "O": 0, "Draws": 0}

        self.create_widgets()
        self.update_status()

    def create_widgets(self):
        header = tk.Label(self.root, text="Tic-Tac-Toe", font=("Helvetica", 18, "bold"))
        header.grid(row=0, column=0, columnspan=3, pady=(8, 4))

        self.status_label = tk.Label(self.root, text="", font=("Helvetica", 12))
        self.status_label.grid(row=1, column=0, columnspan=3)

        # 3x3 grid of buttons
        for i in range(9):
            btn = tk.Button(self.root, text="", font=("Helvetica", 24), width=5, height=2,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=2 + i // 3, column=i % 3, padx=5, pady=5)
            self.buttons.append(btn)

        # Scoreboard
        score_frame = tk.Frame(self.root)
        score_frame.grid(row=5, column=0, columnspan=3, pady=(8, 0))

        self.score_label = tk.Label(score_frame, text=self.score_text(), font=("Helvetica", 11))
        self.score_label.pack()

        # Control buttons
        ctrl_frame = tk.Frame(self.root)
        ctrl_frame.grid(row=6, column=0, columnspan=3, pady=8)

        restart_btn = tk.Button(ctrl_frame, text="Restart Round", command=self.reset_round)
        restart_btn.pack(side="left", padx=6)

        reset_score_btn = tk.Button(ctrl_frame, text="Reset Scoreboard", command=self.reset_scoreboard)
        reset_score_btn.pack(side="left", padx=6)

        quit_btn = tk.Button(ctrl_frame, text="Quit", command=self.root.quit)
        quit_btn.pack(side="left", padx=6)

    def score_text(self):
        return f"X: {self.score['X']}    O: {self.score['O']}    Draws: {self.score['Draws']}"

    def update_status(self):
        self.status_label.config(text=f"Turn: {self.current_player}")
        self.score_label.config(text=self.score_text())

    def on_click(self, idx):
        if self.board[idx] is not None:
            return  # already played

        # mark board and button
        self.board[idx] = self.current_player
        self.buttons[idx].config(text=self.current_player, state="disabled")

        winner, win_line = self.check_winner()
        if winner:
            self.handle_win(winner, win_line)
            return

        if all(self.board):
            # draw
            self.score["Draws"] += 1
            messagebox.showinfo("Draw", "It's a draw!")
            self.update_score_and_disable()
            return

        # switch player
        self.current_player = "O" if self.current_player == "X" else "X"
        self.update_status()

    def check_winner(self):
        wins = [
            (0,1,2), (3,4,5), (6,7,8),  # rows
            (0,3,6), (1,4,7), (2,5,8),  # cols
            (0,4,8), (2,4,6)            # diags
        ]
        for a,b,c in wins:
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                return self.board[a], (a,b,c)
        return None, None

    def handle_win(self, winner, win_line):
        # highlight winning buttons
        for i in win_line:
            self.buttons[i].config(bg="lightgreen")
        self.score[winner] += 1
        messagebox.showinfo("We have a winner!", f"Player {winner} wins!")
        self.update_score_and_disable()

    def update_score_and_disable(self):
        # disable all buttons and update labels
        for btn in self.buttons:
            btn.config(state="disabled")
        self.update_status()

    def reset_round(self):
        # clear board for next round, keep scoreboard
        self.board = [None] * 9
        self.current_player = "X"
        for btn in self.buttons:
            btn.config(text="", state="normal", bg="SystemButtonFace")
        self.update_status()

    def reset_scoreboard(self):
        if messagebox.askyesno("Reset Scoreboard", "Reset scores to zero?"):
            self.score = {"X": 0, "O": 0, "Draws": 0}
            self.reset_round()
            self.update_status()

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.resizable(False, False)
    root.mainloop()
