import pytest

import sys
sys.path.append("./classes")
import tkinter as tk

from cls_user import User
from cls_app import App
from cls_register import Register
from cls_login import Login
from cls_quiz import Quiz
from cls_main_menu import MainMenu
from cls_lesson_results import LessonResults
from cls_lessons import Lessons
from cls_payment import Payment

app = App()
login = Login(master=app)
register = Register(master=app,user_data=login.users)
admin_instance = User.authenticate("bob@gmail.com","b0b") # Create an instance of an admin class for testing of main menu and quiz features.
quiz = Quiz(master=app,user=admin_instance)
main_menu = MainMenu(master=app,user=admin_instance)
app.user = admin_instance # Set the admin_instance as the user in the app class (for classes that require the app class for changing frames)


student_filename = "./data/students.txt"

def test_authenticate():
    """
    Testing for the static function "authenticate" in the user class
    """
    # Valid Student
    auth1 = User.authenticate("test@gmail.com","1234") 
    assert isinstance(auth1,User)

    # Invalid Student
    auth2 = User.authenticate("asd","asdas") 
    assert auth2 == None
    
    # Valid Admin
    auth3 = User.authenticate("bob@gmail.com","b0b") 
    assert isinstance(auth3,User)
    assert auth3.user_id == "admin2"

def test_register():
    """
    Testing for the "register" and "store_new_user_data" functions in the Register class
    """

    # Create a new student with email: pytest@gmail.com and password: 2394345305893480930
    reg1_email = "pytest@gmail.com"
    reg1_pass = "1234"
    register.email_entry.insert(0,reg1_email) # Insert email into the email field
    register.password_entry.insert(0,reg1_pass) # Insert password into the password field
    register.register()

    with open(student_filename, "r", encoding="utf8") as rf:
        lines = rf.readlines()
        for line in lines:
            user_id,email,password = line.strip("\n").split(",")
            if email == reg1_email and password == reg1_pass: #Check if email and password are in the database
                reg1 = True
                line_to_delete = line
    assert reg1 == True 

    # Delete the pytest user after test
    with open(student_filename, "w", encoding="utf8") as wf:
        for line in lines:
            if line != line_to_delete:
                wf.write(line)
    
    register.email_entry.delete(0,tk.END)
    register.password_entry.delete(0,tk.END)

    # Try registering another user with an email already in the database
    reg2_email = "test@gmail.com"
    reg2_pass = "234123123"
    register.email_entry.insert(0,reg2_email)
    register.password_entry.insert(0,reg2_pass)
    register.register()
    reg2 = register.error_var.get() # Read the error variable
    assert reg2 == "Email already registered to an account"
    
    register.email_entry.delete(0,tk.END)
    register.password_entry.delete(0,tk.END)

    # Try registering with an invalid email (No @)
    reg3_email = "testgmail.com"
    reg3_pass = "234123123"
    register.email_entry.insert(0,reg3_email)
    register.password_entry.insert(0,reg3_pass)
    register.register()
    reg3 = register.error_var.get() # Read the error variable
    assert reg3 == "Invalid email address\nPlease Try again"

    register.email_entry.delete(0,tk.END)
    register.password_entry.delete(0,tk.END)

    # Try registering with an invalid password
    reg4_email = "newemail@gmail.com"
    reg4_pass = ""
    register.email_entry.insert(0,reg4_email)
    register.password_entry.insert(0,reg4_pass)
    register.register()
    reg4 = register.error_var.get()
    assert reg4 == "Please enter a password."

def test_quiz():
    """
    Testing for the "read_quiz_data", "construct quiz", "submit_answer" and "show_results" functions in the quiz class
    """

    # Check the correct number of questions are loaded for a quiz
    quiz.quiz_filename = "ai_How AI learns.txt"
    quiz.read_quiz_data()
    quiz1 = len(quiz.quiz_data)
    assert quiz1 == 5 # Expecting 5

    # Check the correct questions are loaded
    quiz1_index = quiz.quiz_data[0]
    quiz1_question = quiz1_index["question"]
    assert quiz1_question == "What are the three common types of machine learning?" # First question of the How AI learns quiz

    quiz.construct_quiz()
    # Correct answers for the AI quiz: A B A C D
    quiz.submit_answer("a")
    choice = "a"
    quiz3 = quiz.correct_ans ==  choice
    assert quiz3 == True
    quiz.submit_answer("c")
    choice = "c"
    quiz4 = quiz.correct_ans ==  choice
    assert quiz4 == False
    quiz.submit_answer("c")
    choice = "c"
    quiz5 = quiz.correct_ans ==  choice
    assert quiz5 == False
    quiz.submit_answer("c")
    choice = "c"
    quiz6 = quiz.correct_ans ==  choice
    assert quiz6 == True
    quiz.submit_answer("d")
    choice = "d"
    quiz7 = quiz.correct_ans == choice
    assert quiz7 == True

    quiz.show_results()
    assert quiz.correct_ans_tally == 3

def test_lesson_results():
    """
    Testing for the "get_results" function in the lesson_results class
    """
    lesson_results = LessonResults(master=app,user=admin_instance)
    lesson_results.get_results()
    # Check that the 1 lesson we completed is the only lesson in the results dictionary
    assert len(lesson_results.results_dict) == 1
    
    lesson_results1 = lesson_results.results_dict["How AI learns"]
    # Check the highest lesson score  is the 60% from the lesson we just did
    assert max(lesson_results1) == '60.0' 

def test_lesson_search():
    lessons = Lessons(master=app, user=admin_instance)
    lesson_buttons = lessons.lesson_buttons

    lessons.search_entry.insert(0, "python")
    row = lessons.lesson_search()
    """
    Test valid payment details.
    """
    #test case for "python input"
    displayed_buttons = []
    for i in lesson_buttons:
        if "python" in lesson_buttons[i]['title'].lower(): # checks if lesson buttons exist for 'python'
            displayed_buttons.append(lesson_buttons[i]['title'])
    expected_buttons = ['The Python Language', 'Datatypes (python)', 'Control structures (python)']
    print(displayed_buttons)

    assert row == len(displayed_buttons) + 2 #checks that expeted amount of buttons have been placed
    for i in expected_buttons:
        assert i in displayed_buttons #checks if displayed buttons match expected buttons
    for i in ['What is AI?', 'How AI learns']:
        assert i not in displayed_buttons # checks that incorrect buttons are not displayed
    """
    Test invalid payment details.
    """
    lessons.search_entry.delete(0, tk.END)
    lessons.search_entry.insert(0, "(Gibberish) 28913yr6h9wiufjks")

    
    row = lessons.lesson_search()
    assert row == 2 #checks that no buttons have been placed

    label_404_info = None
    for widget in lessons.winfo_children():
        if isinstance(widget, tk.Label) and widget.cget("text") == "No lesson found":
            label_404_info = widget.grid_info()
    
    assert label_404_info is not None #checks that error label exists
    
def payment_info_correct_format():
    """
    Test valid payment details.
    """
    payment = Payment(master=app, user_id=admin_instance, email='', password='')
    payment.account_name_textbox.insert(0, "John Doe")
    payment.card_number_textbox.insert(0, "1234567812345678")
    payment.expiry_date_textbox.insert(0, "12/25")
    payment.cvv_textbox.insert(0, "123")

    errors = payment.payment_info_correct_format()
    assert errors == [] # Should not return any errors

    """
    Test invalid payment details.
    """
    payment.account_name_textbox.delete(0, tk.END)  # Clear previous entry
    payment.card_number_textbox.delete(0, tk.END)
    payment.expiry_date_textbox.delete(0, tk.END)
    payment.cvv_textbox.delete(0, tk.END)


    payment.account_name_textbox.insert(0, "")
    payment.card_number_textbox.insert(0, "1234")  # Too short
    payment.expiry_date_textbox.insert(0, "1225")  # Incorrect format
    payment.cvv_textbox.insert(0, "12") # Too short
    
    errors = payment.payment_info_correct_format()
    
    assert "Invalid account name. It should only contain letters and spaces." in errors
    assert "Invalid card number. It should be 16 digits without spaces." in errors
    assert "Invalid expiry date format. Use MM/YY." in errors
    assert "Invalid CVV. It should be 3 or 4 digits." in errors

    """
    Test invalid payment details.
    """
    payment.account_name_textbox.delete(0, tk.END)  # Clear previous entry
    payment.card_number_textbox.delete(0, tk.END)
    payment.expiry_date_textbox.delete(0, tk.END)
    payment.cvv_textbox.delete(0, tk.END)

    payment.account_name_textbox.insert(0, "John Doe")
    payment.card_number_textbox.insert(0, "1234567812345678")
    payment.expiry_date_textbox.insert(0, "13/25") # month out of range
    payment.cvv_textbox.insert(0, "abc")  # numeric

    errors = payment.payment_info_correct_format()

    assert "Invalid expiry date. Month must be between 01-12 and year between 24-99." in errors
    assert "Invalid CVV. It should be 3 or 4 digits." in errors