import tkinter as tk
import sys
sys.path.append("./classes")

from cls_quiz import Quiz
from PIL import Image,ImageTk
class Lessons(tk.Frame):
    
    def __init__(self,master,user):
        super().__init__(master=master)
        self.master = master
        self.user = user
        
        self.lesson_buttons = {}
        self.init_lessons()
        
        # Search function
        self.search_label = tk.Label(self, text="Search for a lesson:",
                                     font=("Arial",14,"bold"))
        self.search_entry = tk.Entry(self,
                                     background="#FFFFFF",
                                    font=("Arial",25),
                                    width="18",
                                    xscrollcommand=True,
                                    foreground="#000000")
        button_image = (Image.open("./images/button.png"))
        button_image_resize = button_image.resize((220,60)) # Resize to 220 to fit screen
        button_image = ImageTk.PhotoImage(button_image_resize)
        self.search_button = tk.Button(self, text="Search", command=self.lesson_search,image=button_image,compound="center",fg="#FFFFFF",borderwidth=0)
        self.search_button.image = button_image

        # View Lesson content
        self.return_to_py_lessons = tk.Button(self, text = "Return to lesson select", command=self.back_to_py_lessons,image=button_image,compound="center",fg="#FFFFFF",borderwidth=0)
        self.return_to_ai_lessons = tk.Button(self, text = "Return to lesson select", command=self.back_to_ai_lessons,image=button_image,compound="center",fg="#FFFFFF",borderwidth=0)
        self.return_to_is_lessons = tk.Button(self, text = "Return to lesson select", command=self.back_to_is_lessons,image=button_image,compound="center",fg="#FFFFFF",borderwidth=0)

        self.return_to_main_menu = tk.Button(self, text = "Return to Main Menu", command=self.back_to_main_menu,
                                             image=self.master.button_image,compound="center",fg="#FFFFFF",borderwidth=0)


        self.py_lesson_title = tk.Label(self, text = "Python Lessons: Click on a lesson to being learning!",
                                        font=("Arial",14,"bold"))
        self.ai_lesson_title = tk.Label(self, text = "Artificial Intelligence Lessons: Click on a lesson to being learning!",
                                        font=("Arial",14,"bold"))
        self.is_lesson_title = tk.Label(self, text = "Info Security Lessons: Click on a lesson to being learning!",
                                        font=("Arial",14,"bold"))

    def init_lessons(self):
        # Python lesson_buttons
        self.add_lesson_btn("The Python Language", "py_content_1.txt", "py_The Python Language.txt")
        self.add_lesson_btn("Datatypes (python)", "py_content_2.txt", "py_Datatypes (python).txt")
        self.add_lesson_btn("Control structures (python)", "py_content_3.txt", "py_Control structures (python).txt")

        # AI Lessons
        self.add_lesson_btn("What is AI?", "ai_content_1.txt", "ai_What is AI.txt")
        self.add_lesson_btn("How can AI increase our productivity?", "ai_content_2.txt", "ai_How can AI increase our productivity.txt")
        self.add_lesson_btn("How AI learns", "ai_content_3.txt", "ai_How AI learns.txt")

        # Info Security lesson_buttons
        self.add_lesson_btn("Introduction to Information Security", "is_content_1.txt", "is_Introduction to Information Security.txt")
        self.add_lesson_btn("Data Encryption Basics", "is_content_2.txt", "is_Data Encryption Basics.txt")
        self.add_lesson_btn("Firewalls & Antivirus", "is_content_3.txt", "is_Firewalls & Antivirus.txt")


    def add_lesson_btn(self, title, filename, quiz_file):
        """
        a function that creates lessons buttons

        Parameters
        ----------
        filename - name of content file you want to access [str]
        quiz_file - correlating quiz txt file [str]
        title - lessons title [str]
        """

        lesson_button = tk.Button(self, text=title, command=lambda: self.view_lesson_content(filename, title, quiz_file),image=self.master.button_image,compound="center",fg="#FFFFFF",borderwidth=0)
        self.lesson_buttons[lesson_button] = {'filename': filename, 'title': title}


    def clear_screen(self):
        """
        Method to clear the screen
        """
        for i in self.winfo_children():
            i.grid_forget()      

    def open_py_lessons(self):
        """
        Shows the buttons for each python lesson
        """
        self.show_lessons()
        self.py_lesson_title.grid(row=1,padx=10,pady=10)

        row = 2
        for i in self.lesson_buttons:
            if self.lesson_buttons[i]['filename'].split("_")[0] == "py": 
                i.grid(row=row, padx=10, pady=10)
                row += 1   
        self.return_to_main_menu.grid(row=row, padx=10, pady=10)

    def open_ai_lessons(self):
        """
        Shows the buttons for each ai lesson
        """
        self.show_lessons()
        self.ai_lesson_title.grid(row=1,padx=10,pady=10)

        row = 2
        for i in self.lesson_buttons:
            if self.lesson_buttons[i]['filename'].split("_")[0] == "ai": 
                i.grid(row=row, padx=10, pady=10)
                row += 1      
        self.return_to_main_menu.grid(row=row, padx=10, pady=10)

    def open_is_lessons(self):
        """
        Shows the buttons for each information security lesson
        """
        self.show_lessons()
        self.is_lesson_title.grid(row=1,padx=10,pady=10)

        row = 2
        for i in self.lesson_buttons:
            if self.lesson_buttons[i]['filename'].split("_")[0] == "is": 
                i.grid(row=row, padx=10, pady=10)
                row += 1  
        self.return_to_main_menu.grid(row=row, padx=10, pady=10)
        
    def open_search(self):
        """
        Ui elements for the search feature
        """
        self.show_lessons()
        self.search_label.grid(row=1, padx=10, pady=10)
        self.search_entry.grid(row=1, column=1, padx=10, pady=10)
        self.search_button.grid(row=1, column=2, padx=10, pady=10)       
        self.return_to_main_menu.grid(row=2,columnspan=2,padx=10,pady=10,sticky="E")


    def back_to_main_menu(self):
        """
        Hides the lesson frame and shows the main menu frame
        """
        self.place_forget()
        self.master.show_main_menu()

    def back_to_py_lessons(self):
        """
        Returns user from the frame containing the lesson content to the python lesson buttons
        """
        self.clear_screen()
        self.open_py_lessons()
    
    def back_to_ai_lessons(self):
        """
        Returns user from the frame containing the lesson content to the ai lesson buttons
        """
        self.clear_screen()
        self.open_ai_lessons()
    
    def back_to_is_lessons(self):
        """
        Returns user from the frame containing the lesson content to the information security lesson buttons
        """
        self.clear_screen()
        self.open_is_lessons()

    def back_to_search(self):
        """
        Returns the user to the search frame
        """
        self.clear_screen()
        self.open_search()

    def show_lessons(self):
        """
        Method to show the lesson_buttons menu.
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)


    # === txt file handling method ===
    def display_content(self, filename):
        """
        reads content from file and places it as a widget

        Parameters
        ----------
        filename - name of content file you want to access [str]
        row_select - intended row number for tkinter grid function
        """
        with open(f"data/content_data/{filename}", 'r', encoding= 'utf-8') as file:
            content = file.read()
        text_widget = tk.Text(self, wrap='word', height=30, width=70,font=("Arial",10))
        text_widget.insert(tk.END, content)  
        scrollbar = tk.Scrollbar(self, orient=tk.VERTICAL, command=text_widget.yview)
        text_widget.config(state=tk.DISABLED, yscrollcommand=scrollbar.set)  
        

        text_widget.grid(row= 2, padx=10, pady=10)  # Place the Text widget in the grid


    # === viewing content ====
    def view_lesson_content(self, filename, title, quiz_file):
        """
        Frame containing the lesson content
        Parameters:
            filename: name of the content file to be accessed (str)
            title: title of the content (str)
            quiz_file: file of the quiz associated with the content file (str)
        """
        self.clear_screen()
        self.title = tk.Label(self, 
                              text = title,
                              font=("Arial",14,"bold"))
        self.title.grid(row=1, padx=10, pady=10)
        self.display_content(filename)
        self.quiz= tk.Button(self, text="Take Quiz", command= lambda: self.start_quiz(quiz_file), compound="center",image=self.master.button_image,fg="#FFFFFF",borderwidth=0)
        self.quiz.grid(row=3, sticky='s', padx=10, pady=10)  
        self.filename = filename
        self.split_file = self.filename.split("_")
        if self.split_file[0] == "py":
            self.return_to_py_lessons.grid(row=4, padx=10, pady=10)
        elif self.split_file [0] == "ai":
            self.return_to_ai_lessons.grid(row=4, padx=10, pady=10)
        else:
            self.return_to_is_lessons.grid(row=4, padx=10, pady=10)
    
    # === quiz ===

    def start_quiz(self,quiz_file):
        """
        Hides the frame containing the content and begins the quiz
        Parameters:
            quiz_file: file of the quiz associated with the content file (str)
        """
        self.place_forget()
        self.quiz = Quiz(master=self.master,user=self.user)
        self.quiz.show_quiz_menu(quiz_file)

    def lesson_search(self):
        """
        Displays the content associated with the user entered keyword
        """
        inquiry = self.search_entry.get().lower()

        self.clear_screen()

        row = 2
        for i in self.lesson_buttons:
            if inquiry in self.lesson_buttons[i]['title'].lower():
                i.grid(row=row,padx=10,pady=5)
                row += 1
             
        if row == 2:
            label_404 = tk.Label(self, text="No lesson found",font=("Arial",14,"bold"))
            label_404.grid(row=1, padx=10, pady=10)  
            self.return_to_main_menu.grid(row=2,padx=10,pady=10)          
        self.return_to_main_menu.grid(row=row,padx=10,pady=10)

        return row
    