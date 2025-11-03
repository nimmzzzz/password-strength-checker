import tkinter as tk
from tkinter import messagebox
import re
import math

# ----------------- Password Strength Functions -----------------

def charset_size(password):
    size = 0
    if re.search(r'[a-z]', password): size += 26
    if re.search(r'[A-Z]', password): size += 26
    if re.search(r'[0-9]', password): size += 10
    if re.search(r'[^A-Za-z0-9]', password): size += 32
    return size

def shannon_entropy(password):
    if not password:
        return 0.0
    freq = {}
    for ch in password:
        freq[ch] = freq.get(ch, 0) + 1
    entropy = 0.0
    length = len(password)
    for count in freq.values():
        p = count / length
        entropy -= p * math.log2(p)
    return entropy * length

def estimate_entropy_by_charset(password):
    N = charset_size(password)
    if N <= 0 or not password:
        return 0.0
    return len(password) * math.log2(N)

def character_types(password):
    return {
        'lower': bool(re.search(r'[a-z]', password)),
        'upper': bool(re.search(r'[A-Z]', password)),
        'digit': bool(re.search(r'[0-9]', password)),
        'special': bool(re.search(r'[^A-Za-z0-9]', password))
    }

def evaluate_strength(password):
    length = len(password)
    types = character_types(password)
    freq_entropy = shannon_entropy(password)
    charset_entropy = estimate_entropy_by_charset(password)
    entropy_bits = min(freq_entropy, charset_entropy)

    if length == 0:
        label = 'Empty'
    elif length < 6 or entropy_bits < 28:
        label = 'Very Weak'
    elif entropy_bits < 40 or sum(types.values()) < 3:
        label = 'Weak'
    elif entropy_bits < 60 or sum(types.values()) == 3:
        label = 'Moderate'
    else:
        label = 'Strong'

    return label, entropy_bits

# ----------------- GUI Section -----------------

def check_password_strength():
    password = entry.get()
    strength, entropy = evaluate_strength(password)
    result_label.config(text=f"Strength: {strength}\nEntropy: {entropy:.2f} bits")

    if strength == "Strong":
        result_label.config(fg="green")
    elif strength == "Moderate":
        result_label.config(fg="orange")
    else:
        result_label.config(fg="red")

# ----------------- Tkinter Setup -----------------

root = tk.Tk()
root.title("🔐 Password Strength Checker")
root.geometry("400x250")
root.config(bg="#f0f0f0")

title_label = tk.Label(root, text="🔐 Password Strength Checker", font=("Arial", 14, "bold"), bg="#f0f0f0")
title_label.pack(pady=10)

entry_label = tk.Label(root, text="Enter your password:", font=("Arial", 11), bg="#f0f0f0")
entry_label.pack()

entry = tk.Entry(root, width=30, show="*", font=("Arial", 11))
entry.pack(pady=5)

check_button = tk.Button(root, text="Check Strength", command=check_password_strength, font=("Arial", 11, "bold"), bg="#007acc", fg="white")
check_button.pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 11, "bold"), bg="#f0f0f0")
result_label.pack(pady=10)

root.mainloop()
