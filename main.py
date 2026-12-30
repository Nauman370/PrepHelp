import tkinter as tk
from tkinter import ttk

main=tk.Tk()
main.geometry("800x600")
style=ttk.Style()
print(style.theme_names())
top_frame=ttk.Frame(main)
top_frame.pack(side="top")
hours_label=ttk.Label(top_frame)

theme_button=ttk.Button