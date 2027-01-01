
from gui.main_window import MainWindow
from gui.menu_screen import MenuScreen


def main():
    app = MainWindow()
    app.show_screen(MenuScreen)
    app.mainloop()


if __name__ == "__main__":
    main()
