import tkinter as tk

class App:

    def __init__(self):

        self.root=tk.Tk()

        self.root.title("Warranty Finder")

        self.listbox=tk.Listbox(
            self.root,
            width=100,
            height=30
        )

        self.listbox.pack()

    def add(self,text):

        self.listbox.insert(tk.END,text)

    def run(self):

        self.root.mainloop()