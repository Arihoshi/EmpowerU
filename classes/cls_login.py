import tkinter as tk
from PIL import Image,ImageTk
import os
import sys
sys.path.append("./classes")

from cls_user import User
from cls_admin import Admin
from cls_main_menu import MainMenu
from cls_register import Register
class Login(tk.Frame):
    
    def __init__(self,master):
        super().__init__(master=master,background="#FFFFFF")
        self.master = master
        self.import_user_data()
        
        logo_image = (Image.open("./images/empoweru_logo.png"))
        logo_image_resize = logo_image.resize((200,200))
        logo_image = ImageTk.PhotoImage(logo_image_resize)

        self.empoweru_label = tk.Label(self,
                                       text="EmpowerU",
                                       font=("Arial",18,"bold"),
                                       background="#FFFFFF",
                                       image=logo_image)
        self.empoweru_label.image = logo_image
        self.empoweru_label.pack()
        self.sign_in_label = tk.Label(self,
                                      text="Login",
                                      font=("Arial",15,"bold"),
                                      background="#FFFFFF")
        self.sign_in_label.pack()
                
        self.invalid_var = tk.StringVar(master=self)
        self.invalid_entry = tk.Label(self,
                                      textvariable=self.invalid_var,
                                      fg="#FF0000",
                                      background="#FFFFFF",
                                      font=("Arial",14))
        self.invalid_entry.pack()
        self.email_text = tk.Label(self,
                                   text="Email address:",
                                   background="#FFFFFF",
                                   font=("Arial",13))
        
        self.email_text.pack(anchor="w")
        self.email_var = tk.StringVar(master=self)
        self.email_entry = tk.Entry(self,
                                    textvariable=self.email_var,
                                    background="#FFFFFF",
                                    font=("Arial",25),
                                    width="18",
                                    xscrollcommand=True,
                                    foreground="#000000")
        self.email_entry.pack()

        self.password_text = tk.Label(self,
                                      text="Password:",
                                      background="#FFFFFF",
                                      font=("Arial",13))
        self.separator = tk.Label(self,
                                  text="",
                                  background="#FFFFFF")
        self.separator.pack(pady="5")

        self.password_var = tk.StringVar(master=self)
        self.password_text.pack(anchor="w")
        self.password_entry = tk.Entry(self,
                                  show="●",
                                  textvariable=self.password_var,
                                  font=("Arial",25),
                                  width="18",
                                  background="#FFFFFF",
                                  xscrollcommand=True,
                                  foreground="#000000")
        self.password_entry.pack()


        self.login_button = tk.Button(self,
                                    text="Login",
                                    command=self.login,
                                    background="#FFFFFF",
                                    image=self.master.button_image,
                                    compound="center",
                                    borderwidth=0,
                                    fg="#FFFFFF",
                                    font=("Arial",13))

        self.separator2 = tk.Label(self,
                            text="",
                            background="#FFFFFF")
        self.separator2.pack(pady="10")
        
        self.login_button.pack(anchor="s")

        self.register_button = tk.Button(self, 
                                        text="Register",
                                        command=self.show_register_menu,
                                        background="#FFFFFF",
                                        image=self.master.button_image,
                                        compound="center",
                                        borderwidth=0,
                                        fg="#FFFFFF",
                                        font=("Arial",13))
        self.register_button.pack(anchor="n")
        
    def import_user_data(self):
        """
        Imports the data for each user and stores an instance of each user class in a list.
        """
        self.users = []
        users_path = "./data/students.txt"
        if os.path.exists(users_path):
            with open(users_path, "r", encoding="utf8") as rf:
                lines = rf.readlines()
            for line in lines:
                user_id,email,password = line.strip("\n").split(",")
                user_obj = User(user_id,email,password)
                self.users.append(user_obj)
        else:
            print(f"{users_path} does not exist.")
    
    def login(self):
        """
        Checks if the inputted email and password match any of the usernames and passwords in the database
        """
        input_email = self.email_entry.get()
        input_password = self.password_entry.get()
        user = User.authenticate(input_email,input_password)
        if user != None:
            if "admin" in user.user_id:
                self.master.user = Admin(user.user_id,user.email,user.password)
            else:
                self.master.user = user
            self.email_var.set("")
            self.password_var.set("")
            self.invalid_var.set("")
            self.master.hide_login()
            self.main_menu = MainMenu(master=self.master,user=user)
            self.main_menu.show_menu()
        else:
            self.invalid_var.set("Invalid email address or password\n Please try again")

    def show_register_menu(self):
        """
        Shows the register menu if the user presses the register button
        """
        self.email_var.set("")
        self.password_var.set("")
        self.invalid_var.set("")
        self.master.hide_login()
        self.master.show_register_background()
        self.register = Register(master=self.master,user_data=self.users)
        self.register.show_menu()
        
    def show_login(self):
        """
        Shows the login frame
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)