from tkinter import *
from tkinter import StringVar, messagebox, LabelFrame
from tkinter import ttk
from tkcalendar import DateEntry
import json
import os


# --- set Root, title, window size ---
root = Tk()
root.title("Health Shift")
root.geometry("500x600")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)

# --- Notebook ---
notebook = ttk.Notebook(root)
notebook.grid(row=0, column=0, sticky="nsew")
tab1 = Frame(notebook)
tab2 = Frame(notebook)
tab3 = Frame(notebook)
notebook.add(tab1, text="Main")
notebook.add(tab2, text="History")
notebook.add(tab3, text="About")

# --- Tab Config ---
tab1.columnconfigure(0, weight=1)
tab1.columnconfigure(1, weight=1)
tab1.columnconfigure(2, weight=1)
tab1.rowconfigure(2, weight=1)
tab2.columnconfigure(0, weight=1)
tab2.rowconfigure(0,weight=1)
tab3.columnconfigure(0, weight=1)
tab3.rowconfigure(0, weight=1)

# --- Tree View Tab 2 ---
tree = ttk.Treeview(tab2, columns=("date", "hours", "mood"), show="headings")
tree.heading("date", text="Date")
tree.heading("hours", text="Hours")
tree.heading("mood", text="Mood")
tree.grid(row=0, column=0)
tree.column("date", width=100)
tree.column("hours", width=100)
tree.column("mood", width=100)

# --- Callbacks ---
def load_json(filename="data.json"):
    if os.path.exists(filename):
        try:
            with open(filename, "r") as f:
                data = json.load(f)
            return data
        except json.JSONDecodeError:
            return {}
    else:
        return {}

def save_data(new_data, filename="data.json"):
    data = load_json(filename)
    if not isinstance(data, list):
        data = []
    data.append(new_data)
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)

def on_save():
    date_worked_json = date.get().strip()
    time_worked_json = time_worked.get().strip()
    mood_json = user_mood.get().strip()

    if time_worked_json and mood_json:
        new_record = {
            "date": date_worked_json,
            "hours": time_worked_json,
            "mood": mood_json
        }
        save_data(new_record, filename="data.json")
        messagebox.showinfo("Saved", f"Entry saved for {date_worked_json}!")
        refresh_tree()
    else:
        messagebox.showwarning("Warning", "Please enter all fields")

def about_clicked():
    messagebox.showinfo("About", "A shift-tracking and mood-correlation app, designed to help users "
                                 "visualize how some shifts may impact their overall mood.")

def date_select(event=None):
    date_worked_label.config(text="Date: \n" + date.get_date().strftime("%Y-%m-%d"))

def time_picker():
    time_label.config(text="Hours Worked: \n" + time_worked.get())

def clicked():
    selected_mood.config(text="Today's Mood: \n" + user_mood.get())

def refresh_tree():
    tree.delete(*tree.get_children())
    tree_data = load_json()
    for record in tree_data:
        tree.insert('', END, values=(record["date"], record["hours"], record["mood"]))

# --- Left Column: Date & Shift Hours ---
left_frame = LabelFrame(tab1, text="Shift Details", font=("Helvetica", 11), padx=10, pady=20)
left_frame.grid(row=2, column=0, padx=30, pady=50, sticky="nsew")

date_label = Label(left_frame, text="Shift Date:", font=("Helvetica", 10))
date_label.grid(row=0, column=0, pady=(0, 0))

date = DateEntry(left_frame, font=("Helvetica", 10))
date.grid(row=1, column=0, pady=(5, 10))
date.bind('<<DateEntrySelected>>', date_select)

time_selection_label = Label(left_frame, text="Hours Worked:", font=("Helvetica", 10))
time_selection_label.grid(row=2, column=0, pady=(5, 0))

time_worked = StringVar()
time_worked.set(" ")
time8 = Radiobutton(left_frame, text="8 Hours", variable=time_worked, value="8", command=time_picker)
time8.grid(row=3, column=0, sticky="w")
time10 = Radiobutton(left_frame, text="10 Hours", variable=time_worked, value="10", command=time_picker)
time10.grid(row=4, column=0, sticky="w")
time12 = Radiobutton(left_frame, text="12 Hours", variable=time_worked, value="12", command=time_picker)
time12.grid(row=5, column=0, sticky="w")

# --- Right Column: Mood ---
right_frame = LabelFrame(tab1, text="Mood Rating", font=("Helvetica", 11), padx=10, pady=20)
right_frame.grid(row=2, column=2, padx=20, pady=50, sticky="nsew")

selection_label = Label(right_frame, text="Rate your mood after your shift:", font=("Helvetica", 10))
selection_label.grid(row=0, column=0, pady=(5, 10))

user_mood = StringVar()
user_mood.set(" ")
r1 = Radiobutton(right_frame, text="1. Dissatisfied", variable=user_mood, value="Dissatisfied", command=clicked)
r1.grid(row=1, column=0, sticky="w")
r2 = Radiobutton(right_frame, text="2. Unhappy", variable=user_mood, value="Unhappy", command=clicked)
r2.grid(row=2, column=0, sticky="w")
r3 = Radiobutton(right_frame, text="3. Alright", variable=user_mood, value="Alright", command=clicked)
r3.grid(row=3, column=0, sticky="w")
r4 = Radiobutton(right_frame, text="4. Happy", variable=user_mood, value="Happy", command=clicked)
r4.grid(row=4, column=0, sticky="w")
r5 = Radiobutton(right_frame, text="5. Satisfied", variable=user_mood, value="Satisfied", command=clicked)
r5.grid(row=5, column=0, sticky="w")

# --- Bottom Row: Output Labels centered across all columns ---
bottom_frame = LabelFrame(tab1, text="Output", font=("Helvetica", 11), padx=20, pady=6)
bottom_frame.grid(row=3, column=0, columnspan=3, pady=20, sticky="ew")
bottom_frame.columnconfigure(0, weight=1)
bottom_frame.columnconfigure(1, weight=1)
bottom_frame.columnconfigure(2, weight=1)

date_worked_label = Label(bottom_frame, text="Date: ", font=("Helvetica", 11))
date_worked_label.grid(row=0, column=0, padx=30, pady=(5,0))

time_label = Label(bottom_frame, text="Hours Worked: ", font=("Helvetica", 11, ))
time_label.grid(row=0, column=1, padx=30, pady=(5,0))

selected_mood = Label(bottom_frame, text="Today's Mood: ",font=("Helvetica", 11))
selected_mood.grid(row=0, column=2, padx=30, pady=(5,0))

# --- Save Frame --- #
save_frame = LabelFrame(tab1, text="Save", font=("Helvetica", 12), padx=10, pady=10)
save_data_button = Button(save_frame, text="Save", command=on_save)
save_data_button.grid(row=2, column=2)
save_frame.columnconfigure(0, weight=1)
save_frame.columnconfigure(1, weight=1)
save_frame.columnconfigure(2, weight=1)
save_frame.columnconfigure(3, weight=1)
save_frame.rowconfigure(0, weight=1)
save_frame.rowconfigure(1, weight=1)
save_frame.rowconfigure(2, weight=1)

#save_image_label = Label(save_frame, text="Save Image: ", font=("Helvetica", 11))
#save_image = PhotoImage(file="icons8-save-50.png")
#grid(row=0, column=0, padx=30, pady=(5,0))


# --- about tab ---
about_label = Label(tab3, text="A shift-tracking and mood-correlation app, designed to help users \n "
                               "visualize how some shifts may impact their overall mood.")
about_label.grid(row=0, column=0, sticky="nsew")



refresh_tree()
root.mainloop()