# Code tha simulates an email program
################################################
# The task is not complete and not right in code
# I can't work out the right solution
###############################################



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
    pass


def list_emails(): # Enumerate emails
    for email in enumerate(inbox):
        print(f"{email}: {email.subject_line}")

    pass


def read_email(index): # Read email address
    for address in enumerate(inbox):
        print(address.email_address)

    pass


def view_unread_emails(): # View unread emails

    pass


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
        read_email()


    elif user_choice == 2:
        view_unread_emails()


    elif user_choice == 3:
        print("Exiting the program. Goodbye!")
        break

    else:
        print("Oops - incorrect input.")
