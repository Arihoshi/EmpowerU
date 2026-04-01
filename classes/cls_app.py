from tkinter import *
import tkinter as tk
import sys
sys.path.append("./classes")

from cls_user import User
from cls_admin import Admin
from cls_login import Login
from cls_main_menu import MainMenu
from PIL import Image, ImageTk
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        super().title("EmpowerU")
        super().geometry("840x840")
        self.resizable(False,False)
        background = tk.PhotoImage("background", file="./images/background.png")
        
        # Set default button (Can be resized later to fit screens)
        self.button_image = (Image.open("./images/button.png"))
        self.button_image_resize = self.button_image.resize((320,60)) 
        self.button_image = ImageTk.PhotoImage(self.button_image_resize)

        self.login_background_label = tk.Label(image=background)
        self.login_background_label.image = background
        self.login_background_label.place(x=-2,y=-2) 
        self.login = Login(master=self)
        self.show_login()

    def show_login(self):
        """
        Displays the home page to make it visible in the main window.
        """
        self.login_background_label.place(x=-2,y=-2)
        self.login.show_login()

    def hide_login(self):
        """
        Hides the home page to make it invisible in the main window.
        """
        self.login_background_label.place_forget()
        self.login.place_forget()
    
    def show_register_background(self):
        """
        Shows the background for the register screen (same as the login background)
        """
        self.login_background_label.place(x=-2,y=-2)
    
    def show_main_menu(self):
        """
        Shows the main menu frame
        """
        self.main_menu = MainMenu(master=self,user=self.user)
        self.main_menu.show_menu()