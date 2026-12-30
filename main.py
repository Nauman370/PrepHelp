import tkinter as tk
from tkinter import ttk

main=tk.Tk()
main.geometry("800x600")
style=ttk.Style()
style.theme_use('clam')
print(style.theme_names())
top_frame=ttk.Frame(main)
top_frame.pack(side="top",fill="x")
hours_label=ttk.Label(top_frame)
theme_button=ttk.Button(top_frame,text="Switch Theme")
theme_button.pack(side="right")
theme_button=ttk.Button

main.mainloop()