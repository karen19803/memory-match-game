
import tkinter as tk
from tkinter import ttk


class MainWindow(tk.Tk):

    def __init__(self):
        super().__init__()

        self.title("Memory Match Game")
        self.geometry("900x650")
        self.minsize(700, 500)

        self.container = ttk.Frame(self)
        self.container.pack(fill="both", expand=True)

        self.current_screen = None

    def show_screen(self, screen_class, **kwargs):
        if self.current_screen is not None:
            self.current_screen.destroy()

        self.current_screen = screen_class(
            self.container,
            self,
            **kwargs
        )

        self.current_screen.pack(fill="both", expand=True)
