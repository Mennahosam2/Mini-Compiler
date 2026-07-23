import tkinter as tk
from tkinter import ttk

reserved_words = {"int", "float", "string", "double", "bool", "char", "for", "while", "if", "do", "return", "break", "continue", "end", "else"}
operators = {"+", "-", "*", "/", "%", "&&", "||", "<", ">", "=", "!", "==", "!="}
symbols = {"(", ")", "{", "}", ",", ";"}

special_meanings = {
    "+": "Plus",
    "-": "Minus",
    "*": "Multiply",
    "/": "Divide",
    "%": "Modulus",
    "&&": "Logical AND",
    "||": "Logical OR",
    "<": "Less Than",
    ">": "Greater Than",
    "=": "Equal",
    "!": "Logical NOT",
    "==": "Equal Equal",
    "!=": "Not Equal",
    "(": "Open Bracket",
    ")": "Close Bracket",
    "{": "Open Curly Bracket",
    "}": "Close Curly Bracket",
    ",": "Comma",
    ";": "Semicolon"
}

def scan_code():
    code = text_input.get("1.0", tk.END).strip()
    tokens = []

    for symbol in special_meanings:
        code = code.replace(symbol, f' {symbol} ')

    words = code.split()

    for word in words:
        if word in reserved_words:
            tokens.append((word, "Reserved Word"))
        elif word in special_meanings:
            tokens.append((word, f"is {special_meanings[word]}"))
        else:
            try:
                number = float(word)
                if '.' in word:
                    tokens.append((word, "is a Float Number"))
                else:
                    tokens.append((word, "is an Integer Number"))
            except ValueError:
                if word.replace('_', '').isalnum():
                    tokens.append((word, "is a Variable"))
                else:
                    tokens.append((word, "Unknown"))

    for i in tree.get_children():
        tree.delete(i)

    for token, token_type in tokens:
        tree.insert("", "end", values=(token, token_type))

root = tk.Tk()
root.title("Phase 1 - Scanner")
root.geometry("600x500")
root.configure(bg="lightgray")  

background_color = "lightgray"
input_color = "gainsboro"
button_color = "gray70"
table_color = "gainsboro"

label = tk.Label(root, text="Enter Your Code:", bg=background_color)
label.pack(pady=5)

text_input = tk.Text(root, height=10, bg=input_color)
text_input.pack(pady=5)

scan_button = tk.Button(root, text="Scan", command=scan_code, bg=button_color, activebackground="gray80")
scan_button.pack(pady=5)

style = ttk.Style()
style.theme_use('default')

style.configure("Treeview",
                background=table_color,
                fieldbackground=table_color,
                foreground="black",
                bordercolor=background_color,
                borderwidth=2)

style.configure("Treeview.Heading",
                background=button_color,
                foreground="black",
                bordercolor=background_color,
                borderwidth=2)

style.map('Treeview', background=[('selected', 'gray60')]) 

tree = ttk.Treeview(root, columns=("Token", "Type"), show="headings")
tree.heading("Token", text="Token")
tree.heading("Type", text="Type")
tree.pack(fill="both", expand=True, pady=5)

root.mainloop()
