import tkinter as tk
from tkinter import ttk
import prephelpback as prep


main=tk.Tk()
main.geometry("800x600")
style=ttk.Style()
style.theme_use('clam')
print(style.theme_names())
style.configure("T.TFrame",background="light blue")
top_frame=ttk.Frame(main,style="T.TFrame")
top_frame.pack(side="top",fill="x")
hours_label=ttk.Label(top_frame)
style.configure("T.Frame",bg="green")
switch=tk.BooleanVar(value=False)
def theme_switch():
    if switch.get():
        style.theme_use("classic")
    else:
        style.theme_use("clam")
theme_button=ttk.Checkbutton(top_frame,text="Switch Theme",variable=switch,command=theme_switch)

theme_button.pack(side="right")
theme_button=ttk.Button
notebook=ttk.Notebook(main)
notebook.pack(fill="x",padx=20,pady=30,expand=True)

timertab=ttk.Frame(notebook)
goalstab=ttk.Frame(notebook)

notebook.add(timertab,text="Timer")
notebook.add(goalstab,text="Plan")

main.mainloop()