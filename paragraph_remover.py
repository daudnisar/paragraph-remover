#-------------------------------------------------------------------------------
# Name:        Paragraph Remover
# Purpose:     Remove specific paragraphs from text files using a GUI
#
# Author:      Awaisnisar
#
# Created:     27/06/2026
# Copyright:   (c) Awaisnisar 2026
# Licence:     MIT
#-------------------------------------------------------------------------------

import tkinter as tk
from tkinter import filedialog, messagebox

# ---------------------------
# Remove paragraph function
# ---------------------------
def remove_paragraph():
    full_text = original_text.get("1.0", tk.END).strip()
    paragraph = remove_text.get("1.0", tk.END).strip()

    if not full_text:
        messagebox.showwarning("Warning", "Please paste the original text.")
        return

    if not paragraph:
        messagebox.showwarning("Warning", "Please paste the paragraph to remove.")
        return

    cleaned = full_text.replace(paragraph, "")

    # Remove extra blank lines
    lines = cleaned.splitlines()
    result = []
    blank = False

    for line in lines:
        if line.strip() == "":
            if not blank:
                result.append("")
            blank = True
        else:
            result.append(line)
            blank = False

    cleaned = "\n".join(result).strip()

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, cleaned)


# ---------------------------
# Copy output
# ---------------------------
def copy_output():
    text = output_text.get("1.0", tk.END)

    if text.strip():
        root.clipboard_clear()
        root.clipboard_append(text)
        messagebox.showinfo("Copied", "Output copied to clipboard.")
    else:
        messagebox.showwarning("Warning", "Nothing to copy.")


# ---------------------------
# Save output
# ---------------------------
def save_output():
    text = output_text.get("1.0", tk.END)

    if not text.strip():
        messagebox.showwarning("Warning", "Nothing to save.")
        return

    filename = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if filename:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Saved", "File saved successfully.")


# ---------------------------
# Clear all
# ---------------------------
def clear_all():
    original_text.delete("1.0", tk.END)
    remove_text.delete("1.0", tk.END)
    output_text.delete("1.0", tk.END)


# ---------------------------
# GUI
# ---------------------------
root = tk.Tk()
root.title("Paragraph Remover")
root.geometry("1200x700")

# Labels
tk.Label(root, text="Original Text", font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=5)
tk.Label(root, text="Paragraph to Remove", font=("Arial", 12, "bold")).grid(row=0, column=1, padx=10, pady=5)
tk.Label(root, text="Output", font=("Arial", 12, "bold")).grid(row=0, column=2, padx=10, pady=5)

# Text Areas
original_text = tk.Text(root, wrap="word", width=45, height=30)
remove_text = tk.Text(root, wrap="word", width=45, height=30)
output_text = tk.Text(root, wrap="word", width=45, height=30)

original_text.grid(row=1, column=0, padx=10, pady=5)
remove_text.grid(row=1, column=1, padx=10, pady=5)
output_text.grid(row=1, column=2, padx=10, pady=5)

# Buttons
button_frame = tk.Frame(root)
button_frame.grid(row=2, column=0, columnspan=3, pady=15)

tk.Button(
    button_frame,
    text="Remove Paragraph",
    command=remove_paragraph,
    bg="#4CAF50",
    fg="white",
    width=20,
    height=2
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame,
    text="Copy Output",
    command=copy_output,
    width=15,
    height=2
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame,
    text="Save Output",
    command=save_output,
    width=15,
    height=2
).grid(row=0, column=2, padx=10)

tk.Button(
    button_frame,
    text="Clear All",
    command=clear_all,
    width=15,
    height=2
).grid(row=0, column=3, padx=10)

root.mainloop()

if __name__ == '__main__':
    pass