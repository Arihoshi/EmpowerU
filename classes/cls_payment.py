import os
import tkinter as tk
from PIL import Image, ImageTk
class Payment(tk.Frame):
    def __init__(self, user_id, email, password, master):
        super().__init__(master=master)  # Initialises the main master window
        self.master = master
        self.user_id = user_id
        self.email = email
        self.password = password

        # Widgets
        self.account_name_label = tk.Label(self, text="Account Name:",font=("Arial",14,"bold"))
        self.account_name_textbox = tk.Entry(self,
                                            background="#FFFFFF",
                                            font=("Arial",25),
                                            width="18",
                                            xscrollcommand=True,
                                            foreground="#000000")

        self.card_number_label = tk.Label(self,text="Card Number:",font=("Arial",14,"bold"))
        self.card_number_textbox = tk.Entry(self,
                                            background="#FFFFFF",
                                            font=("Arial",25),
                                            width="18",
                                            xscrollcommand=True,
                                            foreground="#000000")

        self.expiry_date_label = tk.Label(self,text="Expiry Date (MM/YY):",font=("Arial",14,"bold"))
        self.expiry_date_textbox = tk.Entry(self,
                                            background="#FFFFFF",
                                            font=("Arial",25),
                                            width="18",
                                            xscrollcommand=True,
                                            foreground="#000000")

        self.cvv_label = tk.Label(self,text="CVV:",font=("Arial",14,"bold"))
        self.cvv_textbox = tk.Entry(self,
                                    background="#FFFFFF",
                                    font=("Arial",25),
                                    width="18",
                                    xscrollcommand=True,
                                    foreground="#000000")

        button_image = (Image.open("./images/button.png"))
        button_image_resize = button_image.resize((220,60)) # Resize to 220 to fit screen
        button_image = ImageTk.PhotoImage(button_image_resize)

        self.submit_button = tk.Button(self,text="Submit Payment Details", command=self.enter_payment_details,image=button_image,compound="center",borderwidth=0,fg="#FFFFFF")
        self.return_to_main_menu = tk.Button(self,text="Return to Content Menu", command=self.back_to_main_menu,image=button_image,compound="center",borderwidth=0,fg="#FFFFFF")
        self.delete_button=tk.Button(self,text="Delete Existing Payment Details",command=self.delete_payment_details,image=button_image,compound="center",borderwidth=0,fg="#FFFFFF")
        self.submit_button.image = button_image      
        #feedback labels
        self.edit_prompt_label = None
        self.success_label = None
        self.error_label = None

        # Loads existing details if they exist, so that they can be easily edited
        self.existing_details = self.check_existing_payment_details()

         # Layout for the labels and textboxes using grid
        self.account_name_label.grid(row=1, column=0, padx=10, pady=10, sticky="e")
        self.account_name_textbox.grid(row=1, column=1, padx=10, pady=10)

        self.card_number_label.grid(row=2, column=0, padx=10, pady=10, sticky="e")
        self.card_number_textbox.grid(row=2, column=1, padx=10, pady=10)

        self.expiry_date_label.grid(row=3, column=0, padx=10, pady=10, sticky="e")
        self.expiry_date_textbox.grid(row=3, column=1, padx=10, pady=10)

        self.cvv_label.grid(row=4, column=0, padx=10, pady=10, sticky="e")
        self.cvv_textbox.grid(row=4, column=1, padx=10, pady=10)

        # Place the buttons at the bottom
        self.submit_button.grid(row=5, column=0, padx=10, pady=20)
        self.return_to_main_menu.grid(row=5, column=1, padx=10, pady=20)
        self.delete_button.grid(row=5, column=2, padx=10, pady=20)
        # If existing details were found, populate the fields
        if self.existing_details:
            self.populate_fields_with_existing_details()
   
    def show_payment_details(self):
        """Method to show the payment details GUI."""
        self.place(relx=.5, rely=.5, anchor=tk.CENTER)


    def populate_fields_with_existing_details(self):
        """Populate fields with existing payment details."""
        self.account_name_textbox.insert(0, self.existing_details[1]) 
        self.card_number_textbox.insert(0, self.existing_details[2])  
        self.expiry_date_textbox.insert(0, self.existing_details[3])  
        self.cvv_textbox.insert(0, self.existing_details[4]) 

        # Update the label to inform the user they are editing
        if self.edit_prompt_label:
        # Clear previous label if exists, place a label that explains you can edit the payment details
            self.edit_prompt_label.destroy()  
        self.edit_prompt_label = tk.Label(self,text="Edit existing payment details",font=("Arial",14,"bold"))
        self.edit_prompt_label.grid(row=0, column=1, padx=10, pady=10)

    def payment_info_correct_format(self):
        """Validates the format of the payment details."""
        errors = []

        # Check if account name is a non-empty string with only letters and spaces
        self.account_name = self.account_name_textbox.get()
        if not self.account_name or not all(x.isalpha() or x.isspace() for x in self.account_name):
            errors.append("Invalid account name. It should only contain letters and spaces.")

        # Check if card number is a valid numeric string without spaces of length 16
        self.card_number = self.card_number_textbox.get()
        if not self.card_number.isdigit() or len(self.card_number) != 16:
            errors.append("Invalid card number. It should be 16 digits without spaces.")

        # Check expiry date is in MM/YY format and valid
        self.expiry_date = self.expiry_date_textbox.get()
        try:
            expiry_month, expiry_year = self.expiry_date.split("/")
            expiry_month = int(expiry_month)
            expiry_year = int(expiry_year)
            
            if not (1 <= expiry_month <= 12 and 24 <= expiry_year <= 99):
                errors.append("Invalid expiry date. Month must be between 01-12 and year between 24-99.")
        except ValueError:
            errors.append("Invalid expiry date format. Use MM/YY.")

        # Check CVV is numeric and either 3 or 4 digits
        self.cvv = self.cvv_textbox.get()
        if not self.cvv.isdigit() or len(self.cvv) not in (3, 4):
            errors.append("Invalid CVV. It should be 3 or 4 digits.")

        return errors

    def enter_payment_details(self):
        """Collects payment details from entry fields and stores them."""
        errors = self.payment_info_correct_format()  # Check if payment info is valid
        
        if not errors:
            # If existing details were found, update them instead of creating new
            if self.existing_details:
                self.store_payment_details(overwrite=True)  # Overwrite existing details
                self.clear_fields_after_edit()  # Clear fields after successful entry
            else:
                self.store_payment_details(overwrite=False)  # Create new entry
                self.clear_fields_after_edit()  # Clear fields after successful entry
            if self.error_label is not None:
                self.error_label.destroy()  # Clear previous error message if exists
            # Inform user that details have been saved
            if self.success_label:
                self.success_label.destroy()  # Clear previous success message if exists
            self.success_label = tk.Label(self,text="Payment details saved successfully.",font=("Arial",14),fg="#06402B")
            self.success_label.grid(row=6, column=1,padx=10, pady=10)
        else:
            #Says that there are invalid details
            if self.error_label:
                self.error_label.destroy()  # Clear previous error message if exists
            self.error_label = tk.Label(self,text="\n".join(errors),font=("Arial",10),fg="#FF0000")  # Show all errors
            self.error_label.grid(row=6, column=1)

    def check_existing_payment_details(self):
        """Checks if payment details already exist for the user."""
        if not os.path.exists("./data/payment_details.txt"):
            return None  # No file exists, so we can save new details

        with open("./data/payment_details.txt", "r") as f:
            for line in f:
                user_info = line.strip().split(',')
                if user_info[0] == self.user_id:  # Check if the user_id matches
                    return user_info  # Return existing details
# if no existing details for this user
        return None  

    def store_payment_details(self, overwrite=False):
        """Stores payment details in a file, overwriting existing details if specified."""
        lines = []
        if os.path.exists("./data/payment_details.txt"):
            with open("./data/payment_details.txt", "r") as f:
                lines = f.readlines()

        # If overwriting, remove existing details for this user
        if overwrite:
            lines = [line for line in lines if not line.startswith(f"{self.user_id},")]

        # Add the payment details
        lines.append(f"{self.user_id},{self.account_name},{self.card_number},{self.expiry_date},{self.cvv}\n")

        # Write all details back to the file
        with open("./data/payment_details.txt", "w") as f:
            f.writelines(lines)

    def clear_fields_after_edit(self):
        """method that clears the entry fields after editing or new submission, called upon in delete_payment_details and enter_payment_details """
        self.account_name_textbox.delete(0, tk.END)
        self.card_number_textbox.delete(0, tk.END)
        self.expiry_date_textbox.delete(0, tk.END)
        self.cvv_textbox.delete(0, tk.END)

    def view_payment_details(self):
        return {
            "account_name": self.account_name,
            "expiry_date": self.expiry_date,
            "cvv": self.cvv
        }

    def check_valid_payment(self):
        return all([self.account_name, self.card_number, self.expiry_date, self.cvv])


    def delete_payment_details(self):
        """Deletes existing payment details for the user."""
        if self.check_existing_payment_details() != None:
            if os.path.exists("./data/payment_details.txt"):
                lines = []
                with open("./data/payment_details.txt", "r") as f:
                    lines = f.readlines()
            
                # Remove the user's payment details
                lines = [line for line in lines if not line.startswith(f"{self.user_id},")]

                # Writes the new blank list
                with open("./data/payment_details.txt", "w") as f:
                    f.writelines(lines)

                # Inform user that details have been deleted
                if self.success_label:
                    self.success_label.destroy()  # Clear previous success message if exists
                self.success_label = tk.Label(self,text="Payment details deleted successfully.",font=("Arial",14))
                self.success_label.grid(row=7, column=1, padx=10, pady=10)
                self.clear_fields_after_edit()  # Clear fields after deletion
            else:
                #gets rid of any existing error labels, displays a new one.
                if self.error_label:
                    self.error_label.destroy()  
                self.error_label = tk.Label(self,text="No payment details to delete.",font=("Arial",14))
                self.error_label.grid(row=7, column=1, padx=10, pady=10)
        else:
            # No payment details found for the user
            if self.success_label:
                    self.success_label.destroy()  # Clear previous success message if exists
            if self.error_label:
                self.error_label.destroy()  # Clear previous error message if exists
            self.error_label = tk.Label(self, text="No payment details to delete!", font=("Arial", 14),fg="#FF0000")
            self.error_label.grid(row=7, column=1, padx=10, pady=10)

    def back_to_main_menu(self):
        """Handles returning to the main menu."""
        self.place_forget()
        self.master.show_main_menu()