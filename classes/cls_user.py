import os
class User():
        
    @staticmethod
    def authenticate(input_email,input_password):
        """
        Reads the students.txt and admins.txt file and creates an instance of a user if the entered credentials are correct
        Parameters:
            input_email: User inputted email into the email entry on the login screen (str)
            input_password: User inputted password into the password entry on the login screen (str)
        """
        user_path,admin_path = "./data/students.txt",'./data/admins.txt'
        if os.path.exists(user_path) and os.path.exists(admin_path):
            with open(user_path, "r", encoding="utf8") as rf:
                lines = rf.readlines()
            for line in lines:
                user_id,email,password = line.strip("\n").split(",")
                if input_email == email and input_password == password:
                    return User(user_id,email,password)
            with open(admin_path, "r", encoding="utf8") as rf:
                lines = rf.readlines()
            for line in lines:
                user_id,email,password = line.strip("\n").split(",")
                if input_email == email and input_password == password:
                    return User(user_id,email,password)
        else:
            print(f"Please check subdirectory and file {user_path} and or {admin_path} exists.")

    def __init__(self,user_id,email,password):
        self.user_id = user_id
        self.email = email
        self.password = password
        pass
