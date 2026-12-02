import tkinter as tk
import coffee_class

if __name__ == "__main__":
    window = tk.Tk()
    app = coffee_class.CoffeeMachineGUI(window)
    window.mainloop()