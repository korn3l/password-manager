from tkinter import *
from tkinter import ttk, messagebox
import pyperclip
import string
import random
import json


# ---Password Generator Logic--- #

def generate_password():
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    password_letters = [random.choice(letters) for _ in range(random.randint(5, 10))]
    password_symbols = [random.choice(symbols) for _ in range(random.randint(1, 4))]
    password_numbers = [random.choice(numbers) for _ in range(random.randint(3, 8))]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)
    password = "".join(password_list)

    password_entry.delete(0, END)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---Save Logic--- #

def save_password():
    website = website_entry.get()
    username = username_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
            "email": username,
            "password": password,
        }
    }

    if len(website) == 0 or len(username) == 0 or len(password) == 0:
        messagebox.showwarning(title="Warning", message="Do not leave empty spaces!")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except (FileNotFoundError, json.JSONDecodeError):
            data = {}
        data.update(new_data)

        is_ok = messagebox.askokcancel(title=website, message=f"Are these details correct: \nEmail: {username} \nPassword: {password} \nsave?")

        if is_ok:
            with open("data.json", "w") as data_file:
                json.dump(data, data_file, indent=4)

            website_entry.delete(0, END)
            password_entry.delete(0, END)


# ---Search Logic--- #

def find_password():
    website = search_entry.get()
    if len(website) == 0:
        messagebox.showwarning(title="Warning", message="Please enter a website to search for.")
        return

    try:
        with open("data.json", "r") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showwarning(title="error", message="File not found")
        search_entry.delete(0, END)
        return
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}, Password: {password}")
        else:
            messagebox.showwarning(title="Not Found", message=f"No details for '{website}' exist.")
            search_entry.delete(0, END)

# ---UI--- #
root = Tk()
root.title("Password Manager")

FONT_REGULAR = ("Arial", 14)
FONT_BOLD = ("Arial", 14, "bold")

window_width = 1200
window_height = 800

# getting the screen dimension
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()

# finding center point
center_x = int(screen_width/2 - window_width / 2)
center_y = int(screen_height/2 - window_height / 2)

# set the position of the window to the center of the screen
root.geometry(f'{window_width}x{window_height}+{center_x}+{center_y}')
root.resizable(False, False) #root.resizable(width,height)
root.attributes('-alpha', 1) # transparency - changing 'alpha' form 0 to 1

# changing icon
root.iconbitmap('./assets/lock_icon.ico')

# Frames
home_frame = Frame(root)
add_frame = Frame(root)
search_frame = Frame(root)

for frame in (home_frame, add_frame, search_frame):
    frame.place(relx=0, rely=0, relwidth=1, relheight=1)

def show_frame(frame):
    frame.tkraise()


# creating Canvas - logo
def add_logo(frame):
    canvas = Canvas(frame, height=400, width=400, highlightthickness=0)
    logo_img = PhotoImage(file="./assets/logo.png")
    canvas.create_image(200, 200, image=logo_img)
    canvas.image = logo_img
    canvas.pack(pady=20, padx=0)
    title_label = Label(frame, text="Password Manager", font="Arial, 18")
    title_label.pack(padx=20)

# ---HOME FRAME--- #
add_logo(home_frame)
home_title = Label(home_frame, text="Choose action:", font=("Arial", 18, "bold"))
home_title.pack(pady=20)

home_add_button = Button(home_frame, width=35, command=lambda: show_frame(add_frame), text="Add New Password", font=FONT_REGULAR)
home_add_button.pack(pady=10)

search_button = Button(home_frame, width=35, command=lambda: show_frame(search_frame), text="Search Password", font=FONT_REGULAR)
search_button.pack(pady=10)

# ---ADD FRAME--- #

add_logo(add_frame)
Label(add_frame, text="Add a new Password", font=("Arial", 18, "bold")).pack(pady=10)

# main frame
main_frame = Frame(add_frame)
main_frame.pack(pady=20, padx=20)


# website
website_label = Label(main_frame, text="Website:", font=FONT_REGULAR)
website_label.grid(column=0, row=0, sticky=W, pady=5)

website_entry = Entry(main_frame, width=35)
website_entry.grid(column=1, row=0, columnspan=2, sticky=EW, padx=5)
website_entry.focus()

# email/username
username_label = Label(main_frame, text="Email/Username:", font=FONT_REGULAR)
username_label.grid(column=0, row=1, sticky=W, pady=5)

username_entry = Entry(main_frame, width=35)
username_entry.grid(column=1, row=1, columnspan=2, sticky=EW, padx=5)

# password
password_label = Label(main_frame, text="Password:", font=FONT_REGULAR)
password_label.grid(column=0, row=2, sticky=W, pady=5)

password_entry = Entry(main_frame, width=21, show="*")
password_entry.grid(column=1, row=2, sticky=EW, padx=5)

generate_button = Button(main_frame, command=generate_password, text="Generate Password")
generate_button.grid(column=2, row=2, sticky=EW, padx=5)

# 'add' button
add_button = Button(main_frame, command=save_password, text="Add", font=FONT_REGULAR)
add_button.grid(column=0, row=3, columnspan=3, sticky=EW, padx=5, pady=10)

back_button1 = Button(add_frame, text="<- Back", command=lambda: show_frame(home_frame))
back_button1.pack(pady=10)

# ---SEARCH FRAME--- #
add_logo(search_frame)
Label(search_frame, text="Search Password", font=("Arial", 18, "bold")).pack(pady=10)

search_label = Label(search_frame, text="Website:", font=FONT_REGULAR)
search_label.pack(pady=5)

search_entry = Entry(search_frame, width=35)
search_entry.pack(pady=5)
search_entry.focus()

search_confirm_button = Button(search_frame, text="Search", command=find_password, font=FONT_REGULAR)
search_confirm_button.pack(pady=10)

back_button2 = Button(search_frame, text="<- Back", command=lambda: show_frame(home_frame))
back_button2.pack(pady=10)

show_frame(home_frame)

root.mainloop()