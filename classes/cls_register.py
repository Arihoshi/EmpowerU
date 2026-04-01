import tkinter as tk
import os

class Register(tk.Frame):
    def __init__(self,master,user_data):
        super().__init__(master=master,background="#FFFFFF")
        
        self.master = master
        self.user_data = user_data
        self.register_label = tk.Label(self,
                            text="Register",
                            font=("Arial",15,"bold"),
                            background="#FFFFFF")
        self.register_label.pack()
        
        self.error_var = tk.StringVar(master=self)

        self.error_label = tk.Label(self,
                                    textvariable=self.error_var,
                                    fg="#FF0000",
                                    background="#FFFFFF",
                                    font=("Arial",14))
        self.error_label.pack()
        self.email_text = tk.Label(self,
                                   text="Email address:",
                                   background="#FFFFFF",
                                   font=("Arial",13))
        self.email_text.pack(anchor="w")
        self.email_entry = tk.Entry(self,
                                    font=("Arial",25),
                                    width="18",
                                    background="#FFFFFF",
                                    xscrollcommand=True)
        self.email_entry.pack()
        self.password_text = tk.Label(self,
                                      text="Password:",
                                      background="#FFFFFF",
                                      font=("Arial",13))
        self.separator = tk.Label(self,
                                  text="",
                                  background="#FFFFFF")
        self.separator.pack(pady="5")
        self.password_text.pack(anchor="w")
        self.password_entry = tk.Entry(self,
                                       show="●",
                                       font=("Arial",25),
                                       width="18",
                                       background="#FFFFFF",
                                       xscrollcommand=True)
        self.password_entry.pack()

        self.separator2 = tk.Label(self,
                                  text="",
                                  background="#FFFFFF")
        self.separator2.pack(pady="5")   
        self.confirm_button = tk.Button(self,
                                        text="Confirm",
                                        command=self.register,
                                        background="#FFFFFF",
                                        image=self.master.button_image,
                                        compound="center",
                                        borderwidth=0,
                                        fg="#FFFFFF",
                                        font=("Arial",13))
        self.confirm_button.image = self.master.button_image
        self.confirm_button.pack()
        self.back_button = tk.Button(self,
                                    text="Back",
                                    command=self.back,
                                    background="#FFFFFF",
                                    image=self.master.button_image,
                                    compound="center",
                                    borderwidth=0,
                                    fg="#FFFFFF",
                                    font=("Arial",13))

        self.back_button.pack()


    def register(self):
        """
        Validates user entries and appends them to the students.txt file if they are valid, shows error if not.
        """
        input_email = self.email_entry.get()
        input_password = self.password_entry.get()
        
        email_in_db = False

        for item in self.user_data:
            if item.email == input_email:
                email_in_db = True
                self.error_var.set("Email already registered to an account")

        if not email_in_db:        
            if "@" not in input_email or len(input_email) < 3:
                self.error_var.set("Invalid email address\nPlease Try again")
                
            elif len(input_password) == 0:
                self.error_var.set("Please enter a password.")
            else:
                temp_email = input_email.split("@")
                if "." not in temp_email[1] and len(temp_email[1]) < 4:
                    print("Invalid") 
                else:
                    self.store_new_user_data(input_email,input_password)
                    self.place_forget()
                    self.master.show_login()
    
    def store_new_user_data(self,email,password):
        """
        Writes a line of the new student to the database
        Parameters:
            email: User entered email on the register screen
            password: User entered password on the register screen
        """
        user_id = "student" + str(len(self.user_data) + 1)
        filepath = "./data/students.txt"
        if os.path.exists(filepath):
            with open(filepath, "a", encoding="utf8") as f:
                user_line = f"{user_id},{email},{password}"
                f.write(user_line + "\n")
        else:
            print(f"{filepath} does not exist.")
        

    def back(self):
        """
        Hides the register frame and shows the main menu frame
        """
        self.place_forget()
        self.master.show_login()

    def show_menu(self):
        """
        Method to show the register menu.
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)