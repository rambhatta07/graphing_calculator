import mysql.connector
from tkinter import *
from tkinter import ttk
from main_page import *
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from re import fullmatch
from datetime import date

def login_page():
    global root
    try:
        root.destroy()
    except:
        pass

    root = Tk()
    root.title("Login Page")

    content = ttk.Frame(root, padding=(3, 3, 12, 12))
    login = ttk.Frame(content, borderwidth=10, relief="ridge", width=500, height=200)
    name = Label(content, text='Graphing Calculator', font=('calibre', 20, 'bold'))
    root.resizable(0, 0)

    global name_var, passw_var, wrong_variable
    wrong_variable = StringVar()
    name_var = StringVar()
    passw_var = StringVar()

    name_label = Label(login, text='Username', font=('calibre', 10, 'bold'))
    name_entry = Entry(login, textvariable=name_var, font=('calibre', 10, 'normal'))
    passw_label = Label(login, text='Password', font=('calibre', 10, 'bold'))
    passw_entry = Entry(login, textvariable=passw_var, font=('calibre', 10, 'normal'), show='*')
    sub_btn = Button(login, text='Login', command=submit)
    cre_btn = Button(login, text='Create an account', command=create_account)
    wrong = Label(login, textvariable=wrong_variable, font=('calibre', 10, 'bold'), fg='red')

    name_label.grid(row=0, column=0, padx=10, pady=10)
    name_entry.grid(row=0, column=1, padx=10, pady=10)
    passw_label.grid(row=1, column=0, padx=10, pady=10)
    passw_entry.grid(row=1, column=1, padx=10, pady=10)
    sub_btn.grid(row=2, column=1, padx=10, pady=10)
    cre_btn.grid(row=2, column=0, padx=10, pady=10)
    wrong.grid(row=3, column=0, padx=10, pady=10)
    name.grid(row=0, column=0, padx=5, pady=5)
    content.grid(column=0, row=1, padx=30, pady=30)
    login.grid(column=0, row=1, padx=30, pady=30)

    root.mainloop()


def create_account():
    global root, login
    root.destroy()
    root = Tk()
    root.title("Create Account")

    content = ttk.Frame(root, padding=(3, 3, 12, 12))
    login = ttk.Frame(content, borderwidth=10, relief="ridge", width=500, height=200)
    name = Label(content, text='Graphing Calculator', font=('calibre', 20, 'bold'))
    root.resizable(0, 0)

    global name_var, passw_var, uname_var, email_var, wrong_variable_2
    wrong_variable_2 = StringVar()
    uname_var = StringVar()
    name_var = StringVar()
    email_var = StringVar()
    passw_var = StringVar()

    name_label = Label(login, text='Enter Name', font=('calibre', 10, 'bold'))
    name_entry = Entry(login, textvariable=name_var, font=('calibre', 10, 'normal'))
    email_label = Label(login, text='Enter Email ID', font=('calibre', 10, 'bold'))
    email_entry = Entry(login, textvariable=email_var, font=('calibre', 10, 'normal'))
    uname_label = Label(login, text='Enter Username', font=('calibre', 10, 'bold'))
    uname_entry = Entry(login, textvariable=uname_var, font=('calibre', 10, 'normal'))
    passw_label = Label(login, text='Enter Password', font=('calibre', 10, 'bold'))
    passw_entry = Entry(login, textvariable=passw_var, font=('calibre', 10, 'normal'), show='*')
    sub_btn = Button(login, text='Submit', command=submit_acc_det)
    wrong = Label(login, textvariable=wrong_variable_2, font=('calibre', 10, 'bold'), fg='red')

    name_label.grid(row=0, column=0, padx=10, pady=10)
    name_entry.grid(row=0, column=1, padx=10, pady=10)
    email_label.grid(row=1, column=0, padx=10, pady=10)
    email_entry.grid(row=1, column=1, padx=10, pady=10)
    uname_label.grid(row=2, column=0, padx=10, pady=10)
    uname_entry.grid(row=2, column=1, padx=10, pady=10)
    passw_label.grid(row=3, column=0, padx=10, pady=10)
    passw_entry.grid(row=3, column=1, padx=10, pady=10)
    sub_btn.grid(row=4, column=0, padx=10, pady=10)
    wrong.grid(row=5, column=0, padx=10, pady=10)

    name.grid(row=0, column=0, padx=5, pady=5)
    content.grid(column=0, row=1, padx=30, pady=30)
    login.grid(column=0, row=1, padx=30, pady=30)

    root.mainloop()


def submit_acc_det():
    global root, login, name_var, passw_var, uname_var, email_var, wrong_variable_2
    name = name_var.get()
    password = passw_var.get()
    uname = uname_var.get()
    email = email_var.get()

    if not check(email):
        wrong_variable_2.set("Invalid Email ID")
    elif len(uname) < 8:
        wrong_variable_2.set("Username must be at least 8 characters")
    elif len(password) < 8:
        wrong_variable_2.set("Password must be at least 8 characters")
    else:
        command = "SELECT * FROM USERS_LIST WHERE Username = %s"
        try:
            a = mysql.connector.connect(host='localhost', user='root', passwd='sample', database='user')
            c = a.cursor()
            c.execute(command, (uname,))
            r = c.fetchall()
            if not len(r):
                dat = date.today()
                sql = "INSERT INTO users_list (Name, Username, Password, Date_Of_Creation, Email) VALUES (%s, %s, %s, %s, %s)"
                details = (name, uname, password, str(dat), email)
                c.execute(sql, details)
                a.commit()
                wrong_variable_2.set("Account Created Successfully! Click continue to Login")
                Button(login, text='Continue', command=login_page).grid(row=4, column=1, padx=10, pady=10)
                mail(uname, password, email, name)
            else:
                wrong_variable_2.set("Username Taken! Please enter another Username.")
        except Exception as e:
            wrong_variable_2.set(str(e))


def mail(uname, password, email, name):
    try:
        mail_content = f"Dear {name},\n\nThank you for registering for Graphing Calculator.\nYour credentials:\nUsername: {uname}\nPassword: {password}"
        sender_address = 'graphingcalculator2022@gmail.com'
        sender_pass = '2022grapher'
        receiver_address = email
        message = MIMEMultipart()
        message['From'] = sender_address
        message['To'] = receiver_address
        message['Subject'] = 'Graph Calculator App Registration'
        message.attach(MIMEText(mail_content, 'plain'))
        session = smtplib.SMTP('smtp.gmail.com', 587)
        session.starttls()
        session.login(sender_address, sender_pass)
        session.sendmail(sender_address, receiver_address, message.as_string())
        session.quit()
    except Exception as e:
        print("Mail error:", e)


def check(email):
    regex = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
    return bool(fullmatch(regex, email))


def submit():
    global name_var, passw_var, root, wrong_variable
    name = name_var.get()
    password = passw_var.get()
    command = "SELECT * FROM USERS_LIST WHERE Username = %s AND Password = %s"
    try:
        a = mysql.connector.connect(host='localhost', user='root', passwd='sample', database='user')
        c = a.cursor()
        c.execute(command, (name, password))
        r = c.fetchall()
    except Exception as e:
        wrong_variable.set(str(e))
        return

    if not r:
        wrong_variable.set("Wrong Password")
    else:
        root.destroy()
        main_page()


login_page()
