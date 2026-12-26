from tkinter import *
import tkinter as tk
import os

try:
    from tkcalendar import DateEntry
except ImportError:
    class DateEntry(Entry):
        def __init__(self, master=None, **kwargs):
            kwargs.pop("date_pattern", None)
            kwargs.pop("background", None)
            kwargs.pop("foreground", None)
            kwargs.pop("borderwidth", None)
            super().__init__(master, **kwargs)


root= tk.Tk()
root.title("sign in form")
root.geometry("470x340")
#title
title = Label(root, text="Data Entry Form", font="Calibri 20 bold")
title.grid(row=0, column=0, pady=10, columnspan=4)
#first and last name
fname_label = Label(root, text="First Name")
fname_label.grid(row=1, column=0, padx=10, sticky="we")
fname_entry = Entry(root, width=20)
fname_entry.grid(row=1, column=1)

lname_label = Label(root, text="   last Name")
lname_label.grid(row=1, column=2, padx=10)
lname_entry = Entry(root, width=20)
lname_entry.grid(row=1, column=3, pady=5)
#birth date
birth_label = Label(root, text="   Birth Date")
birth_label.grid(row=2, column=0, padx=10, sticky="we")
birth_entry = DateEntry(
    root,
    width=18,
    date_pattern="yyyy-mm-dd",
    background="darkblue",
    foreground="white",
    borderwidth=2
)
birth_entry.grid(row=2, column=1, pady=5, columnspan=3, sticky="we")
#gender
gender_label = Label(root, text="Gender")
gender_label.grid(row=3, column=0, padx=10, sticky="we")
gender = StringVar()
gender.set("none")
male = Radiobutton(root, text="male", variable=gender, value="male")
male.grid(row=3, column=1, pady=5, sticky="we")
female = Radiobutton(root, text="female", variable=gender, value="female")
female.grid(row=3, column=2, pady=5, sticky="we")
#address
text_label = Label(root, text="Address")
text_label.grid(row=4, column=0, padx=10, sticky="nw")
text_entry = Text(root, width=20, height=5)
text_entry.grid(row=4, column=1, pady=5, columnspan=3, sticky="we")
#buttons
def record():
  firstName=fname_entry.get()
  lastName=lname_entry.get()
  gender_= gender.get()
  birthDate=birth_entry.get()
  addres=text_entry.get("1.0","end-1c")
  text=firstName + "," + lastName + "," + gender_ + "," + birthDate + "," + addres + "\n"
  csv_path = r"C:\Users\sosom\OneDrive\Desktop\web devolobment tranning\pythonCode\data\file.csv"
  os.makedirs(os.path.dirname(csv_path), exist_ok=True)
  with open(csv_path,"a",encoding="utf-8")as file:
    file.write(text)
    clear_form()

def clear_form():
  fname_entry.delete(0, END)
  lname_entry.delete(0, END)
  birth_entry.delete(0, END)
  gender.set("none")
  text_entry.delete("1.0", END)
  fname_entry.focus_set()

save = Button(root, text="save", command=record)
save.grid(row=5,column=1,padx=10, sticky="e", ipadx=10)

clear = Button(root, text="clear", command=clear_form)
clear.grid(row=5,column=2,padx=10,sticky="w", ipadx=10)
root.mainloop()

