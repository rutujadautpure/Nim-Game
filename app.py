import math
import tkinter as tk
from tkinter import messagebox

# ---------- Game logic ----------
INITIAL_PILES = [1, 3, 4, 5]
piles = INITIAL_PILES.copy()
selected_pile = None
game_over = False


def is_game_over(state):
    return sum(state) == 0


def minimax(state, is_maximizing, alpha, beta):
    if is_game_over(state):
        return -1 if is_maximizing else 1

    if is_maximizing:
        best_score = -math.inf
        for index, count in enumerate(state):
            for remove in range(1, count + 1):
                next_state = state.copy()
                next_state[index] -= remove
                score = minimax(next_state, False, alpha, beta)
                best_score = max(best_score, score)
                alpha = max(alpha, score)
                if beta <= alpha:
                    break
        return best_score

    best_score = math.inf
    for index, count in enumerate(state):
        for remove in range(1, count + 1):
            next_state = state.copy()
            next_state[index] -= remove
            score = minimax(next_state, True, alpha, beta)
            best_score = min(best_score, score)
            beta = min(beta, score)
            if beta <= alpha:
                break
    return best_score


def best_move(state):
    best_score = -math.inf
    move = None
    for index, count in enumerate(state):
        for remove in range(1, count + 1):
            next_state = state.copy()
            next_state[index] -= remove
            score = minimax(next_state, False, -math.inf, math.inf)
            if score > best_score:
                best_score = score
                move = (index, remove)
    return move


# ---------- UI helpers ----------
BG = "#F3F6FC"
CARD = "#FFFFFF"
INK = "#17233C"
MUTED = "#71809B"
ACCENT = "#526DF5"
ACCENT_DARK = "#4058D8"
GREEN = "#20A779"
BORDER = "#E1E7F2"


def make_button(parent, text, command, **kwargs):
    options = {
        "font": ("Segoe UI", 10, "bold"),
        "bd": 0,
        "relief": "flat",
        "cursor": "hand2",
        "padx": 14,
        "pady": 10,
    }
    options.update(kwargs)
    return tk.Button(parent, text=text, command=command, **options)


def draw_piles():
    for index, card in enumerate(pile_cards):
        count = piles[index]
        stones = "  ".join(["●"] * count) if count else "—"
        card.config(
            text=f"PILE {index + 1}\n\n{stones}\n\n{count} stone{'s' if count != 1 else ''}",
            bg=ACCENT if selected_pile == index else CARD,
            fg="white" if selected_pile == index else INK,
            activebackground=ACCENT_DARK if selected_pile == index else "#EDF1FF",
            activeforeground="white" if selected_pile == index else INK,
            highlightbackground=ACCENT if selected_pile == index else BORDER,
        )
    total_label.config(text=f"{sum(piles)} stones remaining")
    update_remove_buttons()


def update_remove_buttons():
    for widget in remove_frame.winfo_children():
        widget.destroy()

    if selected_pile is None:
        prompt = tk.Label(
            remove_frame, text="Choose a pile above to see your move options.",
            font=("Segoe UI", 10), bg=CARD, fg=MUTED
        )
        prompt.pack(pady=8)
        return

    count = piles[selected_pile]
    if count == 0:
        return

    for amount in range(1, count + 1):
        button = make_button(
            remove_frame, f"− {amount}",
            lambda value=amount: player_turn(value),
            bg="#EDF1FF", fg=ACCENT, activebackground="#DDE4FF",
            activeforeground=ACCENT_DARK, width=7
        )
        button.pack(side="left", padx=5, pady=4)


def choose_pile(index):
    global selected_pile
    if game_over or piles[index] == 0:
        return
    selected_pile = index
    status_label.config(text=f"Pile {index + 1} selected — how many stones will you remove?", fg=ACCENT)
    draw_piles()


def player_turn(amount):
    global selected_pile
    if game_over or selected_pile is None:
        return

    index = selected_pile
    if amount < 1 or amount > piles[index]:
        return

    piles[index] -= amount
    status_label.config(text=f"You removed {amount} stone{'s' if amount != 1 else ''} from pile {index + 1}.", fg=GREEN)
    selected_pile = None
    draw_piles()

    if is_game_over(piles):
        finish_game("You win! Great move 🎉")
        return

    root.after(650, computer_turn)


def computer_turn():
    if game_over:
        return

    index, amount = best_move(piles)
    piles[index] -= amount
    draw_piles()
    status_label.config(
        text=f"Computer removed {amount} stone{'s' if amount != 1 else ''} from pile {index + 1}. Your turn!",
        fg=INK
    )

    if is_game_over(piles):
        finish_game("Computer wins. Better luck next time!")
    else:
        status_label.config(text="Your turn — choose a pile to make your move.", fg=ACCENT)


def finish_game(message):
    global game_over
    game_over = True
    status_label.config(text=message, fg=GREEN if "You win" in message else INK)
    for widget in remove_frame.winfo_children():
        widget.destroy()
    tk.Label(remove_frame, text="Start a new round whenever you're ready.",
             font=("Segoe UI", 10), bg=CARD, fg=MUTED).pack(pady=8)
    messagebox.showinfo("Game over", message)


def reset_game():
    global piles, selected_pile, game_over
    piles = INITIAL_PILES.copy()
    selected_pile = None
    game_over = False
    status_label.config(text="Your turn — choose a pile to make your move.", fg=ACCENT)
    draw_piles()


# ---------- Window ----------
root = tk.Tk()
root.title("Nim — The Stone Game")
root.configure(bg=BG)
root.resizable(False, False)

outer = tk.Frame(root, bg=BG, padx=30, pady=24)
outer.pack()

header = tk.Frame(outer, bg=BG)
header.pack(fill="x", pady=(0, 18))

tk.Label(header, text="NIM", font=("Segoe UI", 27, "bold"), bg=BG, fg=INK).pack(anchor="w")
tk.Label(
    header, text="A little strategy goes a long way.",
    font=("Segoe UI", 11), bg=BG, fg=MUTED
).pack(anchor="w", pady=(2, 0))

board = tk.Frame(outer, bg=CARD, padx=22, pady=20, highlightbackground=BORDER, highlightthickness=1)
board.pack(fill="x")

topline = tk.Frame(board, bg=CARD)
topline.pack(fill="x", pady=(0, 15))
tk.Label(topline, text="THE BOARD", font=("Segoe UI", 10, "bold"), bg=CARD, fg=MUTED).pack(side="left")
total_label = tk.Label(topline, text="", font=("Segoe UI", 10, "bold"), bg=CARD, fg=ACCENT)
total_label.pack(side="right")

piles_frame = tk.Frame(board, bg=CARD)
piles_frame.pack(fill="x")

pile_cards = []
for index in range(len(INITIAL_PILES)):
    card = make_button(
        piles_frame, "", lambda i=index: choose_pile(i),
        font=("Segoe UI", 12, "bold"), bg=CARD, fg=INK,
        activebackground="#EDF1FF", activeforeground=INK,
        width=12, height=6, wraplength=130,
        highlightthickness=2, highlightbackground=BORDER
    )
    card.pack(side="left", expand=True, fill="both", padx=5)
    pile_cards.append(card)

instructions = tk.Label(
    outer, text="1. Select a pile     2. Choose how many stones to remove",
    font=("Segoe UI", 10), bg=BG, fg=MUTED
)
instructions.pack(pady=(16, 10))

action_card = tk.Frame(outer, bg=CARD, padx=18, pady=15, highlightbackground=BORDER, highlightthickness=1)
action_card.pack(fill="x")

tk.Label(action_card, text="REMOVE STONES", font=("Segoe UI", 9, "bold"),
         bg=CARD, fg=MUTED).pack(anchor="w")
remove_frame = tk.Frame(action_card, bg=CARD)
remove_frame.pack(fill="x", pady=(8, 2))

status_label = tk.Label(
    outer, text="Your turn — choose a pile to make your move.",
    font=("Segoe UI", 10, "bold"), bg=BG, fg=ACCENT
)
status_label.pack(pady=16)

footer = tk.Frame(outer, bg=BG)
footer.pack(fill="x")
tk.Label(footer, text="You vs. Computer", font=("Segoe UI", 9), bg=BG, fg=MUTED).pack(side="left")
make_button(
    footer, "↻  New game", reset_game,
    bg=INK, fg="white", activebackground="#2B3B5D",
    activeforeground="white"
).pack(side="right")

draw_piles()
root.mainloop()
