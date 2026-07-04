import tkinter as tk
from tkinter import ttk

def calculate_probability():
    try:
        # Get values from input boxes
        t_val = float(entry_target.get())
        s_val = float(entry_score.get())
        w_val = float(entry_wickets.get())
        o_val = float(entry_overs.get())
        
        # Core match logic variables
        runs_left = t_val - s_val
        balls_left = 120 - int(o_val * 6)
        wickets_left = 10 - w_val
        
        if balls_left <= 0 or wickets_left <= 0:
            if runs_left <= 0:
                win_prob = 100.0
            else:
                win_prob = 0.0
        else:
            overs_left = balls_left / 6.0
            rrr = runs_left / overs_left
            
            # Predictive math heuristic engine (Logistic curve simulation)
            base_prob = 1.0 / (1.0 + 2.718 ** (0.4 * (rrr - 8.5)))
            win_prob = (1.0 - base_prob) * 100
            
            # Wicket weight adjustments
            if wickets_left <= 3:
                win_prob -= (4 - wickets_left) * 15
            
            # Clip bounds between 0% and 100%
            win_prob = max(0.0, min(100.0, win_prob))
            
        loss_prob = 100.0 - win_prob
        
        # Display the result labels
        lbl_result_bat.config(text=f"🏏 {combo_bat.get()} Win Chance: {win_prob:.1f}%")
        lbl_result_bowl.config(text=f"🥎 {combo_bowl.get()} Win Chance: {loss_prob:.1f}%")
        
    except ValueError:
        lbl_result_bat.config(text="❌ Please enter valid numerical inputs!")
        lbl_result_bowl.config(text="")

# --- GUI Window Setup ---
root = tk.Tk()
root.title("IPL Win Predictor Dashboard")
root.geometry("450x500")
root.resizable(False, False)

# App Title Banner
title = tk.Label(root, text="🏏 IPL WIN PREDICTOR", font=("Arial", 16, "bold"))
title.pack(pady=10)

teams = ['Royal Challengers Bengaluru', 'Mumbai Indians', 'Chennai Super Kings', 'Kolkata Knight Riders', 'Delhi Capitals', 'Rajasthan Royals']

# Layout setup using simple labels and entry boxes
tk.Label(root, text="Chasing Team:", font=("Arial", 10)).pack(anchor="w", padx=40)
combo_bat = ttk.Combobox(root, values=teams, width=40)
combo_bat.set(teams[0])
combo_bat.pack(pady=2)

tk.Label(root, text="Bowling Team:", font=("Arial", 10)).pack(anchor="w", padx=40)
combo_bowl = ttk.Combobox(root, values=teams, width=40)
combo_bowl.set(teams[1])
combo_bowl.pack(pady=2)

tk.Label(root, text="Target Score:", font=("Arial", 10)).pack(anchor="w", padx=40)
entry_target = tk.Entry(root, width=43)
entry_target.insert(0, "185")
entry_target.pack(pady=2)

tk.Label(root, text="Current Score:", font=("Arial", 10)).pack(anchor="w", padx=40)
entry_score = tk.Entry(root, width=43)
entry_score.insert(0, "123")
entry_score.pack(pady=2)

tk.Label(root, text="Wickets Fallen (0-9):", font=("Arial", 10)).pack(anchor="w", padx=40)
entry_wickets = tk.Entry(root, width=43)
entry_wickets.insert(0, "3")
entry_wickets.pack(pady=2)

tk.Label(root, text="Overs Completed:", font=("Arial", 10)).pack(anchor="w", padx=40)
entry_overs = tk.Entry(root, width=43)
entry_overs.insert(0, "14.0")
entry_overs.pack(pady=2)

# Calculation Trigger Button
btn_calc = tk.Button(root, text="🔮 Calculate Win Probability", font=("Arial", 11, "bold"), bg="#106ebe", fg="white", command=calculate_probability, width=32)
btn_calc.pack(pady=20)

# Output Results Labels Block
lbl_result_bat = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="#1e7e34")
lbl_result_bat.pack(pady=5)

lbl_result_bowl = tk.Label(root, text="", font=("Arial", 12, "bold"), fg="#bd2130")
lbl_result_bowl.pack(pady=5)

# Keep window active
root.mainloop()