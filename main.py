import tkinter as tk
from tkinter import ttk
import prephelpback as prep


main=tk.Tk()
main.geometry("800x600")
style=ttk.Style()
style.theme_use('clam')
style.configure("T.TFrame",background="#FAF7F2")
main.configure(bg="#FAF7F2")

top_frame=ttk.Frame(main,style="T.TFrame")
top_frame.pack(side="top",fill="both")
style.configure("L.TLabel",foreground="purple",font=("Arial",32),background="#FAF7F2")
title_label=ttk.Label(top_frame,text="Prep",style="L.TLabel")
title_label.pack(side="left")
style.configure("H.TLabel",foreground="pink",font=("Bold",32),background="#FAF7F2")
title_label2=ttk.Label(top_frame,text="Help",style="H.TLabel")
title_label2.pack(side="left")


hours_label=ttk.Label(top_frame)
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
notebook.pack(fill="x",side="top")
timertab=ttk.Frame(notebook)
goalstab=ttk.Frame(notebook)

notebook.add(timertab,text="Timer")
notebook.add(goalstab,text="Plan")

main.mainloop()