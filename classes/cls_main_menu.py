import tkinter as tk
from tkinter import messagebox
import sys
sys.path.append("./classes")

from cls_lessons import Lessons
from cls_payment import Payment
from cls_lesson_results import LessonResults
import os
class MainMenu(tk.Frame):
    def __init__(self,master,user):
        super().__init__(master=master)
        self.master = master
        self.user = user
        self.lessons = Lessons(master=self.master,user=self.user)
        self.payment = Payment(self.user.user_id, self.user.email, self.user.password, master=self.master) #Make an instance of the Payment class
        lessons_title = tk.Label(self, 
                                 text = "Lessons",
                                 font=("Arial",18,"bold"))
        

        self.payment = Payment(self.user.user_id, self.user.email, self.user.password,master=self.master)
        self.lesson_results = LessonResults(self.master,self.user)
        self.python_button = tk.Button(self, 
                                  text = "Coding in Python", 
                                  command=self.show_py_lessons,
                                  image=self.master.button_image,
                                  compound="center",
                                  fg="#FFFFFF",
                                  borderwidth=0)
        self.python_button.image = self.master.button_image
        ai_button = tk.Button(self, 
                              text = "Artificial Intelligence", 
                              command=self.show_ai_lessons,
                              image=self.master.button_image,
                              compound="center",
                              fg="#FFFFFF",
                              borderwidth=0)
        cybersecurity_button = tk.Button(self, 
                            text = "Info Security", 
                            command=self.show_is_lessons,
                            image=self.master.button_image,
                            compound="center",
                            fg="#FFFFFF",
                            borderwidth=0)


        self.payment_details_button = tk.Button(self, 
                                                text="Payment Details", 
                                                command=self.payment_details_page,
                                                image=self.master.button_image,
                                                compound="center",
                                                fg="#FFFFFF",
                                                borderwidth=0)
   
        self.account_label = tk.Label(self,
                                 text="Account",
                                 font=("Arial",18,"bold"))
        self.lesson_results_button = tk.Button(self, 
                                               text="View Lesson Results", 
                                               command=self.show_lesson_results_screen,
                                               image=self.master.button_image,
                                               compound="center",
                                               fg="#FFFFFF",
                                               borderwidth=0)
        self.delete_account_button = tk.Button(self,
                                               text = "Delete Account",
                                               command=self.delete_account,
                                               image=self.master.button_image,
                                               compound="center",
                                               fg="#FFFFFF",
                                               borderwidth=0)

        self.logout_button = tk.Button(self,
                                  text="Logout",
                                  command=self.logout,
                                  image=self.master.button_image,
                                  compound="center",
                                  fg="#FFFFFF",
                                  borderwidth=0)
        
        search_button = tk.Button(self,
                                  text="Search Lessons",
                                  command=self.show_search,
                                  image=self.master.button_image,
                                  compound="center",
                                  fg="#FFFFFF",
                                  borderwidth=0)
        

        search_button.grid(row=1,pady=5)
        lessons_title.grid(row=2,pady=5)
        self.python_button.grid(row=3,pady=5)
        ai_button.grid(row=4,pady=5)
        cybersecurity_button.grid(row=5,pady=5)
        self.account_label.grid(row=6,pady=5)
        self.payment_details_button.grid(row=7,pady=5)
        self.lesson_results_button.grid(row=8,pady=5)
        self.delete_account_button.grid(row=9,pady=5)
        self.logout_button.grid(row=10,pady=5)

    def show_py_lessons(self):
        """
        Shows the python lessons in the lesson class
        """
        if self.payment.check_existing_payment_details() or "admin" in self.user.user_id:
            self.place_forget()
            self.lessons.open_py_lessons()
        else:
            messagebox.showinfo("Payment Required", "Please enter your payment details to access Python lessons.")

    def show_ai_lessons(self):
        """
        Shows the ai lessons in the lesson class
        """
        if self.payment.check_existing_payment_details() or "admin" in self.user.user_id:
            self.place_forget()
            self.lessons.open_ai_lessons()
        else:
            messagebox.showinfo("Payment Required", "Please enter your payment details to access AI lessons.")

    def show_search(self):
        """
        Shows the search menu in the lesson class
        """
        if self.payment.check_existing_payment_details() or "admin" in self.user.user_id:
            self.place_forget()
            self.lessons.open_search()
        else:
            messagebox.showinfo("Payment Required", "Please enter your payment details to access AI lessons.")     

    def logout(self):
        """
        Returns the user to the login screen
        """
        self.place_forget()
        self.master.show_login()
    
    def show_menu(self):
        """
        Method to show the receptionist menu in the main window.
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)

    def payment_details_page(self):
        """
        Hides the main menu frame and shows the payment details frame 
        """
        self.place_forget()
        self.payment.show_payment_details()  # Opens the payment details page
    
    def show_lesson_results_screen(self):
        """
        Hides the main menu frame and shows the lesson results frame 
        """
        self.place_forget()
        self.lesson_results.show_lesson_results()
    
    def show_is_lessons(self):
        """
        Shows the information security lessons from the lesson class
        """
        if self.payment.check_existing_payment_details() or "admin" in self.user.user_id:
            self.place_forget()
            self.lessons.open_is_lessons()
        else:
            messagebox.showinfo("Payment Required", "Please enter your payment details to access Cyber Security lessons.")
    
    def delete_account(self):
        """
        Deletes the account currently signed in
        """
        confirm_delete = messagebox.askyesno(title="Delete Account",
                            message="Are you sure you want to delete your account?\nThis action cannot be undone.",
                            icon="warning")
        if confirm_delete:
            user_path,admin_path = "./data/students.txt",'./data/admins.txt'
            if os.path.exists(user_path) and os.path.exists(admin_path):
                print(self.user.user_id)
                if "student" in self.user.user_id:
                    print("True")
                    with open(user_path, "r", encoding="utf8") as rf:
                        user_lines = rf.readlines()
                        with open(user_path,"w") as wf:
                            for line in user_lines:
                                if line != f"{self.user.user_id},{self.user.email},{self.user.password}\n":
                                    wf.write(line)
                else:
                    with open(admin_path, "r", encoding="utf8") as rf:
                        admin_lines = rf.readlines()
                        with open(admin_path,"w") as wf:
                            for line in admin_lines:
                                if line != f"{self.user.user_id},{self.user.email},{self.user.password}\n":
                                    wf.write(line)
            else:
                print(f"Please check subdirectory and file {user_path} and/or {admin_path} exists.")
            self.payment.delete_payment_details()
            self.place_forget()
            self.master.show_login()
