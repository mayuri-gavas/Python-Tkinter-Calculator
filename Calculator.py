print("Mayuri Gavas ")
import tkinter as tk

root = tk.Tk()
root.title("Mayuri calculator")

cal = tk.Entry(root, width=25, justify="right")
cal.grid(row=0, column=0, columnspan=4)

tk.Button(root, text="7", width=5).grid(row=1, column=0)
tk.Button(root, text="8", width=5).grid(row=1, column=1)
tk.Button(root, text="9", width=5).grid(row=1, column=2)
tk.Button(root, text="/", width=5).grid(row=1, column=3)

tk.Button(root, text="4", width=5).grid(row=2, column=0)
tk.Button(root, text="5", width=5).grid(row=2, column=1)
tk.Button(root, text="6", width=5).grid(row=2, column=2)
tk.Button(root, text="*", width=5).grid(row=2, column=3)

tk.Button(root, text="1", width=5).grid(row=3, column=0)
tk.Button(root, text="2", width=5).grid(row=3, column=1)
tk.Button(root, text="3", width=5).grid(row=3, column=2)
tk.Button(root, text="-", width=5).grid(row=3, column=3)

tk.Button(root, text="C", width=5).grid(row=4, column=0)
tk.Button(root, text="0", width=5).grid(row=4, column=1)
tk.Button(root, text="=", width=5).grid(row=4, column=2)
tk.Button(root, text="+", width=5).grid(row=4, column=3)

root.mainloop()