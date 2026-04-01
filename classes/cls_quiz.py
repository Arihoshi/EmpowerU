import tkinter as tk
from tkinter import messagebox
import os
class Quiz(tk.Frame):
    def __init__(self,master,user):
        super().__init__(master=master)
        self.user = user
        self.master = master
        self.question_idx = 0
        self.choice_comp = []
        self.quiz_data = []  # Initialize quiz_data


    def clear_screen(self):
        """
        Method to clear the screen
        """
        for i in self.winfo_children():
            i.pack_forget()      


    def read_quiz_data(self):
        """
        Reads the questions from the respective txt file in the quiz_data folder and creates a list of dictionaries containing questions, choices and answers
        """
        quiz_data = []
        with open(f"./data/quiz_data/{self.quiz_filename}", 'r') as file:
            for line in file:
                parts = line.strip().split('/')
                question = parts[0]  # The question is the first part
                choices = parts[1:-1]  # The choices are in between (should only have 4)
                answer = parts[-1]  # The correct answer is the last part
                quiz_data.append(
                    {
                        "question": question,
                        "choices": choices,
                        "answer": answer
                    }
                )
        self.quiz_data = quiz_data

    def construct_quiz(self):
        """
        Determines the questions to be displayed and the answer buttons. 
        """

        self.read_quiz_data()
        self.clear_screen()

        question_data = self.quiz_data[self.question_idx]

        question_label = tk.Label(self, text=question_data["question"],font=("Arial",14,"bold"))
        question_label.pack(pady=10)

        self.choice_a = tk.Button(self,
                                    text=f"A) {question_data['choices'][0]}",
                                    image=self.master.button_image,
                                    compound="center",
                                    command=lambda: self.submit_answer("a"),
                                    fg="#FFFFFF",
                                    borderwidth=0)

        self.choice_b = tk.Button(self,
                                    text=f"B) {question_data['choices'][1]}",
                                    image=self.master.button_image,
                                    compound="center",
                                    command=lambda: self.submit_answer("b"),
                                    fg="#FFFFFF",
                                    borderwidth=0)

        self.choice_c = tk.Button(self,
                                    text=f"C) {question_data['choices'][2]}",
                                    image=self.master.button_image,
                                    compound="center",
                                    command=lambda: self.submit_answer("c"),
                                    fg="#FFFFFF",
                                    borderwidth=0)

        self.choice_d = tk.Button(self,
                                    text=f"D) {question_data['choices'][3]}",
                                    image=self.master.button_image,
                                    compound="center",
                                    command=lambda: self.submit_answer("d"),
                                    fg="#FFFFFF",
                                    borderwidth=0)

        self.choice_a.pack()
        self.choice_b.pack()
        self.choice_c.pack()
        self.choice_d.pack()



    def submit_answer(self,choice):
        """
        Handles answer submission, checks correctness, and moves to the next question.
        Parameters:
            choice: Button the user clicked as a str ("a","b","c","d")
        """
        self.correct_ans = self.quiz_data[self.question_idx]["answer"]
        self.choice_comp.append(choice) # compilation of choices

        if choice == self.correct_ans:
            messagebox.showinfo("Result", "Correct!")
        else:
            messagebox.showinfo("Result", f"Incorrect! The correct answer was {self.correct_ans}.")


        self.question_idx += 1
        if self.question_idx < len(self.quiz_data):
            self.construct_quiz()
        else:
            self.show_results()

    def show_results(self):
        """
        Displays the quiz results at the end.
        """

        self.correct_ans_tally = 0

        for i in range(len(self.quiz_data)):
            if self.choice_comp[i] == self.quiz_data[i]["answer"]:
                self.correct_ans_tally += 1
        self.result_percent = self.correct_ans_tally/len(self.quiz_data) * 100
        messagebox.showinfo("Results", f"Quiz Complete! You got {self.correct_ans_tally}/{len(self.quiz_data)} ({self.result_percent}%) correct.")
        self.store_results()
        self.place_forget()
        self.master.show_main_menu()

    def show_quiz_menu(self,filename):
        """
        Shows the quiz frame calls the construct_quiz function to create the quiz questions
        """
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)
        self.quiz_filename = filename
        self.construct_quiz()

    def store_results(self):
        """
        Stores the results from the quiz to the quiz_results.txt file
        """
        filepath = "./data/quiz_results.txt"

        if os.path.exists(filepath):
            with open(filepath, "a", encoding="utf8") as f: 
                results_line = f"{self.user.user_id},{self.quiz_filename[3:-4]},{self.correct_ans_tally}/{len(self.quiz_data)},{self.result_percent}"
                f.write(results_line + "\n")
        else:
            print(f"{filepath} does not exist.")
    