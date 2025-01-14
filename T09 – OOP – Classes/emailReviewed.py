# Code tha simulates an email program



class Email:#create the class email

    def __init__(self, email_address, subject_line, email_content): # Constructor
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False

    def mark_as_read(self): # Function to mark an email as read
        self.has_been_read = True


inbox = []
def populate_inbox(): # Function to get the emails on the inbox
    inbox.append(Email("jose@gmail.com", "New Project",
                       "New project has been accepted"))

    inbox.append(Email("felicity@gmail.com", "Project review",
                       "This a project review"))

    inbox.append(Email("carlotta@gmail.com", "Project finished",
                       "The project has been finished"))


def list_emails(): # Enumerate emails
    for i, email in enumerate(inbox):
        print(f"{i}: {email.subject_line}")



def read_email(index): # Read email address
    email = inbox[index]
    print("\n Email address")
    print(f" From: {email.email_address}")
    print("\n Email subject")
    print(f" Subject: {email.subject_line}")
    print("\nEmail content")
    print(f"Email content: {email.email_content}")
    email.mark_as_read()



def view_unread_emails(): # View unread emails
    unread_emails = []
    for i, email in enumerate(inbox): # Getting the unread into a list
        if not email.has_been_read:
            unread_emails.append((i, email))
    if not unread_emails:
        print("No unread emails:")
    else:
        for i, email in unread_emails: # Printing the unread emails
            print(f"{i}: {email.subject_line}")


populate_inbox() # Calling the function and run the main program
while True: # Loop for reading the input option
    user_choice = int(
        input(
            """\nWould you like to:
    1. Read an email
    2. View unread emails
    3. Quit application

    Enter selection: """
        )
    )

    if user_choice == 1:
        list_emails() # Calling the list emails function
        try:
            email_index = int(input("\nEnter the index of the email you want to read: "))
            read_email(email_index)
        except ValueError:
            print("Invalid input.")


    elif user_choice == 2:
        view_unread_emails()


    elif user_choice == 3:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Oops - incorrect input.")
