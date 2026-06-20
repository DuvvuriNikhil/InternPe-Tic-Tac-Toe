import tkinter as tk
from tkinter import messagebox
import random

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.configure(bg="#f9f9f9")  # Light gray background

        self.player = None
        self.computer = None
        self.current_player = None
        self.buttons = [[None]*3 for _ in range(3)]

        self.ask_player_choice()

    def ask_player_choice(self):
        self.choice_window = tk.Toplevel(self.root)
        self.choice_window.title("Choose Player")
        self.choice_window.geometry("300x180")
        self.choice_window.configure(bg="#ffffff")
        self.choice_window.grab_set()

        tk.Label(self.choice_window, text="Tic Tac Toe", font=("Arial", 18, "bold"), bg="#ffffff", fg="#333333").pack(pady=(15, 5))
        tk.Label(self.choice_window, text="Choose your player: X or O (or Q to quit)", font=("Arial", 11), bg="#ffffff", fg="#333333").pack(pady=(0, 10))

        self.choice_entry = tk.Entry(self.choice_window, font=("Arial", 14), justify='center', width=5)
        self.choice_entry.pack(pady=5)

        btn_frame = tk.Frame(self.choice_window, bg="#ffffff")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="OK", font=("Arial", 11), bg="#e0e0e0", width=8, command=self.process_choice).pack(side="left", padx=10)
        tk.Button(btn_frame, text="Cancel", font=("Arial", 11), bg="#e0e0e0", width=8, command=self.root.destroy).pack(side="left", padx=10)

    def process_choice(self):
        choice = self.choice_entry.get().strip().upper()
        if choice == 'Q':
            messagebox.showinfo("Exit", "Thanks for playing.")
            self.root.destroy()
            return
        if choice in ('X', 'O'):
            self.player = choice
            self.computer = 'O' if choice == 'X' else 'X'
            self.current_player = 'X'
            self.choice_window.destroy()
            self.root.deiconify()
            self.create_buttons()

            if self.current_player == self.computer:
                self.root.after(500, self.computer_move)
        else:
            messagebox.showerror("Invalid", "Please enter X, O, or Q only.")

    def create_buttons(self):
        for i in range(3):
            for j in range(3):
                btn = tk.Button(self.root, text=" ", font=('Arial', 32), width=4, height=2,
                                bg="#dfefff", activebackground="#cce5ff",
                                command=lambda row=i, col=j: self.on_button_click(row, col))
                btn.grid(row=i, column=j, padx=8, pady=8)
                self.buttons[i][j] = btn

    def on_button_click(self, row, col):
        if self.current_player != self.player:
            return
        btn = self.buttons[row][col]
        if btn["text"] == " ":
            btn["text"] = self.player
            if self.check_winner(self.player):
                messagebox.showinfo("Game Over", f"You ({self.player}) win!")
                self.reset_board()
                return
            elif self.is_board_full():
                messagebox.showinfo("Game Over", "It's a tie.")
                self.reset_board()
                return
            self.current_player = self.computer
            self.root.after(500, self.computer_move)

    def computer_move(self):
        empty_cells = [(r, c) for r in range(3) for c in range(3) if self.buttons[r][c]["text"] == " "]
        if not empty_cells:
            return
        row, col = random.choice(empty_cells)
        self.buttons[row][col]["text"] = self.computer
        if self.check_winner(self.computer):
            messagebox.showinfo("Game Over", f"Computer ({self.computer}) wins.")
            self.reset_board()
            return
        if self.is_board_full():
            messagebox.showinfo("Game Over", "It's a tie.")
            self.reset_board()
            return
        self.current_player = self.player

    def check_winner(self, player):
        b = self.buttons
        for i in range(3):
            if b[i][0]["text"] == b[i][1]["text"] == b[i][2]["text"] == player:
                return True
        for i in range(3):
            if b[0][i]["text"] == b[1][i]["text"] == b[2][i]["text"] == player:
                return True
        if b[0][0]["text"] == b[1][1]["text"] == b[2][2]["text"] == player:
            return True
        if b[0][2]["text"] == b[1][1]["text"] == b[2][0]["text"] == player:
            return True
        return False

    def is_board_full(self):
        return all(btn["text"] != " " for row in self.buttons for btn in row)

    def reset_board(self):
        messagebox.showinfo("New Game", "Starting a new game.")
        for row in self.buttons:
            for btn in row:
                btn["text"] = " "
        self.ask_player_choice()
        if self.root.winfo_exists():
            self.current_player = 'X'
            if self.current_player == self.computer:
                self.root.after(500, self.computer_move)

if __name__ == "__main__":
    root = tk.Tk()
    root.withdraw()
    game = TicTacToe(root)
    root.mainloop()
