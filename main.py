from tkinter import *
from tkinter import messagebox
from PIL import ImageTk
import os

# ---------------- Registration Window ---------------- #
def open_register_window():
    global reg_usernameEntry, reg_passwordEntry, reg_confirmEntry, registerWindow
    
    registerWindow = Toplevel(window)
    registerWindow.title("Register New User")
    registerWindow.geometry("500x350+450+200")
    registerWindow.resizable(False, False)
    registerWindow.grab_set()

    regFrame = Frame(registerWindow, background='white', bd=2, relief=RIDGE)
    regFrame.pack(padx=30, pady=30)

    Label(regFrame, text='New Username', font=('Poppins', 14, 'bold'), bg='white').grid(row=0, column=0, pady=10, padx=10, sticky='w')
    reg_usernameEntry = Entry(regFrame, font=('Poppins', 14), bd=2, fg='royalblue', relief=GROOVE)
    reg_usernameEntry.grid(row=0, column=1, pady=10, padx=10)

    Label(regFrame, text='New Password', font=('Poppins', 14, 'bold'), bg='white').grid(row=1, column=0, pady=10, padx=10, sticky='w')
    reg_passwordEntry = Entry(regFrame, font=('Poppins', 14), bd=2, fg='royalblue', show='*', relief=GROOVE)
    reg_passwordEntry.grid(row=1, column=1, pady=10, padx=10)

    Label(regFrame, text='Confirm Password', font=('Poppins', 14, 'bold'), bg='white').grid(row=2, column=0, pady=10, padx=10, sticky='w')
    reg_confirmEntry = Entry(regFrame, font=('Poppins', 14), bd=2, fg='royalblue', show='*', relief=GROOVE)
    reg_confirmEntry.grid(row=2, column=1, pady=10, padx=10)

    Button(regFrame, text='Register', font=('Poppins', 12, 'bold'),
           width=15, fg='white', bg='#0078D7', cursor='hand2',
           command=register_user, relief=RAISED).grid(row=3, columnspan=2, pady=20)


def register_user():
    username = reg_usernameEntry.get()
    password = reg_passwordEntry.get()
    confirm = reg_confirmEntry.get()
    
    if username == '' or password == '' or confirm == '':
        messagebox.showerror('Error', 'All fields are required', parent=registerWindow)
        return
    if password != confirm:
        messagebox.showerror('Error', 'Passwords do not match', parent=registerWindow)
        return
        
    try:
        with open('users.txt', 'r') as f:
            for line in f:
                if line.startswith(username + ','):
                    messagebox.showerror('Error', 'Username already exists', parent=registerWindow)
                    return
    except FileNotFoundError:
        pass

    with open('users.txt', 'a') as f:
        f.write(f"{username},{password}\n")

    messagebox.showinfo('Success', 'Registration successful. You can now log in.', parent=registerWindow)
    registerWindow.destroy()


# ---------------- Login Function ---------------- #
def login():
    entered_username = usernameEntry.get()
    entered_password = passwordEntry.get()
    
    if entered_username == '' or entered_password == '':
        messagebox.showerror('Error', 'Fields cannot be empty')
        return

    try:
        with open('users.txt', 'r') as f:
            for line in f:
                stored_username, stored_password = line.strip().split(',')
                if entered_username == stored_username and entered_password == stored_password:
                    messagebox.showinfo('Success', f'Welcome {entered_username}!')
                    window.destroy()
                    import sms  # Load main app
                    return
            messagebox.showerror('Invalid User', 'Invalid username or password')

    except FileNotFoundError:
        messagebox.showerror('Error', 'No users registered yet. Please register first.')
    except Exception as e:
        messagebox.showerror('Error', f'An error occurred: {e}')


# ---------------- Main Login Window ---------------- #
window = Tk()
window.geometry("1280x720+0+0")
window.title('Login Page | Student Management System')
window.resizable(False, False)

# Background image
backgroundImage = ImageTk.PhotoImage(file='project/bgg.jpg')
bgLabel = Label(window, image=backgroundImage)
bgLabel.place(x=0, y=0)

# Login Frame (white box)
loginFrame = Frame(window, bg='white', bd=3, relief=RAISED)
loginFrame.place(relx=0.5, rely=0.5, anchor=CENTER)

# Logo image
logoImage = PhotoImage(file='project/education.png')
logoLabel = Label(loginFrame, image=logoImage, bg='white')
logoLabel.grid(row=0, column=0, columnspan=2, pady=(20, 5))

# Heading
Label(loginFrame, text="Student Management System", font=('Poppins', 20, 'bold'),
      fg='royalblue', bg='white').grid(row=1, column=0, columnspan=2, pady=(5, 20))

# Username
usernameImage = PhotoImage(file='project/user.png')
usernameLabel = Label(loginFrame, image=usernameImage, text='  Username', compound=LEFT,
                      font=('Poppins', 14, 'bold'), bg='white')
usernameLabel.grid(row=2, column=0, pady=10, padx=20, sticky='w')
usernameEntry = Entry(loginFrame, font=('Poppins', 14), bd=2, relief=GROOVE, fg='royalblue', width=25)
usernameEntry.grid(row=2, column=1, pady=10, padx=10)

# Password
passwordImage = PhotoImage(file='project/padlock.png')
passwordLabel = Label(loginFrame, image=passwordImage, text='  Password', compound=LEFT,
                      font=('Poppins', 14, 'bold'), bg='white')
passwordLabel.grid(row=3, column=0, pady=10, padx=20, sticky='w')
passwordEntry = Entry(loginFrame, font=('Poppins', 14), bd=2, relief=GROOVE, fg='royalblue', show='*', width=25)
passwordEntry.grid(row=3, column=1, pady=10, padx=10)

# Buttons
loginButton = Button(loginFrame, text='Login', font=('Poppins', 12, 'bold'),
                     width=15, fg='white', bg='#0078D7', cursor='hand2',
                     activebackground='#005fa3', activeforeground='white',
                     command=login)
loginButton.grid(row=4, column=1, pady=(20, 10))

registerButton = Button(loginFrame, text='Register', font=('Poppins', 12, 'bold'),
                        width=15, fg='white', bg='green', cursor='hand2',
                        activebackground='darkgreen', activeforeground='white',
                        command=open_register_window)
registerButton.grid(row=5, column=1, pady=(0, 25))

window.mainloop()
