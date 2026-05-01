import random 
import tkinter as tk

agents = {
    "Duelist": ["Jett", "Reyna", "Phoenix", "Raze", "Yoru", "Neon", "Iso"],
    "Controller": ["Brimstone", "Omen", "Viper", "Astra", "Harbor"],
    "Initiator": ["Sova", "Breach", "Skye", "KAY/O", "Fade", "Gekko"],
    "Sentinel": ["Sage", "Killjoy", "Cypher", "Chamber", "Deadlock"]
}

def pick_agent(roles):
    result = random.choice(agents[roles])
    label.config(text=f" your  agent is {result}")

root = tk.Tk()
root.title("valorant agent picker")
root.geometry("300x250")

title = tk.Label(root, text="choose a role", font=("Arial", 14))
title.pack(pady=10)

duelist_btn = tk.Button(root, text="Duelist", command=lambda: pick_agent("Duelist"))
duelist_btn.pack(pady=5)

controller_btn = tk.Button(root, text="Controller", command=lambda: pick_agent("Controller"))
controller_btn.pack(pady=5)

initiator_btn = tk.Button(root, text="Initiator", command=lambda: pick_agent("Initiator"))
initiator_btn.pack(pady=5)

sentinel_btn = tk.Button(root, text="Sentinel", command=lambda: pick_agent("Sentinel"))
sentinel_btn.pack(pady=5)

label = tk.Label(root, text="", font=("Arial", 12))
label.pack(pady=20)
root.mainloop()
