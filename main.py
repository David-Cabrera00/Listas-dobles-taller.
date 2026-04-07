import tkinter as tk
from metro_route_app import MetroRouteApp


def main() -> None:
    root = tk.Tk()
    app = MetroRouteApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()