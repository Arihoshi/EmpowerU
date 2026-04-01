import tkinter as tk
import os

class LessonResults(tk.Frame):
    def __init__(self,master,user):
        super().__init__(master=master)
        self.user = user
        self.master = master

        self.error_var = tk.StringVar()
        self.error_label = tk.Label(self,
                                    textvariable=self.error_var,
                                    font=("Arial",13,"bold"))


        self.back_button = tk.Button(self,
                                     text="Back To Main Menu",
                                     command=self.back_to_main_menu,
                                     image=self.master.button_image,
                                     compound="center",
                                     fg="#FFFFFF",
                                     borderwidth=0)
        
        self.back_button.image = self.master.button_image
        self.scores_label = tk.Label(self,
                                  text="Lesson High Scores",
                                  font=("Arial",14,"bold"))

        self.score_results_var = tk.StringVar(self)

        self.score_results_label = tk.Label(self,
                                          textvariable=self.score_results_var,
                                          font=("Arial",13))

        self.error_label.pack(padx=10,pady=10)
        self.scores_label.pack(padx=10,pady=10)
        self.score_results_label.pack(padx=10,pady=10)


        self.back_button.pack(padx=10,pady=10)
        self.get_results()

    def get_results(self):
        """
        Reads the quiz_results.txt file and appends the results to a dictionary that is used to set the self.score_results_var to the completed lessons and highest score in those lessons
        """
        self.all_user_results = []
        self.quiz_names = []
        results_path = "./data/quiz_results.txt"
        if os.path.exists(results_path):
            with open(results_path, "r", encoding="utf8") as rf:
                lines = rf.readlines()
            for line in lines:
                user_id,quiz_name,score,percent = line.strip("\n").split(",")
                if user_id == self.user.user_id:
                    self.all_user_results.append([quiz_name,score,percent])
                    if quiz_name not in self.quiz_names:
                        self.quiz_names.append(quiz_name)
        else:
            print(f"{results_path} does not exist.")

        if len(self.all_user_results) == 0:
            self.scores_label.destroy()
            self.error_var.set("You haven't completed any lessons! Complete a lesson to view results")
        else:
            self.results_dict = {}
            for i in self.quiz_names:
                temp_scores = []
                for j in range(len(self.all_user_results)):
                    if self.all_user_results[j][0] == i:
                        temp_scores.append(self.all_user_results[j][2])
                self.results_dict[i] = temp_scores

            results_display = ""
            for lesson, lesson_percent in self.results_dict.items():
                temp_percents = []
                for item in lesson_percent:
                    temp_percents.append(float(item))
                highest_score = max(temp_percents)
                results_display += f"Lesson: {lesson}, Highest Score: {highest_score}%" + "\n"
            
            self.score_results_var.set(results_display)

    def show_lesson_results(self):
        """
        Shows the lesson_results frame
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)

    def back_to_main_menu(self):
        """
        Hides the lesson_results frame and shows the main menu
        """
        self.place_forget()
        self.master.show_main_menu()