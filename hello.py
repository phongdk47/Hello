#Project descripton:
import tkinter as tk

root = tk.Tk()
root.title("Xin chào")
root.geometry("300x150")

label = tk.Label(root, text="Chào bạn!", font=("Arial", 20))
label.pack(pady=30)

root.mainloop()
