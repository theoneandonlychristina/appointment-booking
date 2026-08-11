import tkinter as tk
from tkinter import messagebox
import mysql.connector
import os
#database
def connect():
    conn=mysql.connector.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        user=os.environ.get("DB_USER", "root"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "clinic")
    )
    return conn
# tkinter window
window=tk.Tk()
window.title("Wellness Clinic")
window.geometry("600x700")
window.configure(bg="#f0f8ff")
tk.Label(window,text="Welcome to Wellness Clinic!", font=("Verdana",15,"italic"),bg="#f0f8ff").pack()
tk.Label(window,text="Enter full name:",font=("Verdana",12,"bold"),bg="#f0f8ff").pack()
name_entry=tk.Entry(window)
name_entry.pack()
tk.Label(window,text="Enter date of birth",font=("Verdana",12,"bold"),bg="#f0f8ff").pack()
dob_entry=tk.Entry(window)
dob_entry.insert(0,"YYYY-MM-DD")
dob_entry.pack()
tk.Label(window, text="Select Gender:",font=("Verdana", 12, "bold"), bg="#f0f8ff").pack()
gender = tk.StringVar()
tk.Radiobutton(window, text="Male", variable=gender, value="Male", bg="#f0f8ff").pack()
tk.Radiobutton(window, text="Female", variable=gender, value="Female", bg="#f0f8ff").pack()
txt=tk.Label(window, text="",font=("Verdana",13,),bg="#f0f8ff",wraplength=400)
txt.pack()
fever=tk.BooleanVar()
cold=tk.BooleanVar()
headache=tk.BooleanVar()
body_ache=tk.BooleanVar()
sore_throat=tk.BooleanVar()
rashes=tk.BooleanVar()
itchiness=tk.BooleanVar()
dizziness=tk.BooleanVar()
fatigue=tk.BooleanVar()
running_nose=tk.BooleanVar()
stuffed_nose=tk.BooleanVar()
cough=tk.BooleanVar()
joint_pain=tk.BooleanVar()
irritated_eye=tk.BooleanVar()
stomach_ache=tk.BooleanVar()
excessive_sneezing=tk.BooleanVar()
breathlessness=tk.BooleanVar()
diarrhoea=tk.BooleanVar()
nausea=tk.BooleanVar()
vomiting=tk.BooleanVar()
sh_pain=tk.BooleanVar()
chest_pain=tk.BooleanVar()
swelling=tk.BooleanVar()
chills=tk.BooleanVar()
pale_skin=tk.BooleanVar()
flu = ["Cold", "Cough", "Fever", "Headache"]
food_poisoning = ["Nausea", "Vomiting", "Diarrhoea","Stomach Ache"]
allergy = ["Rashes", "Itchiness", "Excessive Sneezing"]
common_cold = ["Running Nose", "Cough", "Sore Throat", "Stuffed Nose"]
arthritis = ["Joint Pain", "Swelling", "Body Ache"]
anaemia = ["Fatigue", "Dizziness", "Headache", "Pale Skin"]
tonsillitis = ["Fever", "Sore Throat"]
viral_fever = ["Fever", "Headache", "Chills/Shivering"]
cardiac = ["Cough", "Breathlessness", "Chest Pain"]
appendicitis = ["Sharp Pain in Abdomen"]
conjunctivitis = ["Irritated Eye", "Rashes"]
diagnosis_map = {'flu':'general','gastritis':'general','food_poisoning':'general','allergy':'dermatologist','common_cold':'ENT',
                 'arthritis':'orthopedic','anaemia':'general','tonsillitis':'ENT','viral_fever':'general','cardiac':'cardiologist',
                 'appendicitis':'general','conjunctivitis':'ophthalmologist'}
def diagnose():
    symptoms=[]
    global pd
    if fever.get():
        symptoms.append("Fever")
    if cold.get():
        symptoms.append("Cold")
    if headache.get():
        symptoms.append("Headache")
    if body_ache.get():
        symptoms.append("Body Ache")
    if sore_throat.get():
        symptoms.append("Sore Throat")
    if rashes.get():
        symptoms.append("Rashes")
    if itchiness.get():
        symptoms.append("Itchiness")
    if dizziness.get():
        symptoms.append("Dizziness")
    if fatigue.get():
        symptoms.append("Fatigue")
    if running_nose.get():
         symptoms.append("Running Nose")
    if stuffed_nose.get():
        symptoms.append("Stuffed Nose")
    if cough.get():
        symptoms.append("Cough")
    if joint_pain.get():
        symptoms.append("Joint Pain")
    if irritated_eye.get():
        symptoms.append("Irritated Eye")
    if stomach_ache.get():
        symptoms.append("Stomach Ache")
    if excessive_sneezing.get():
        symptoms.append("Excessive Sneezing")
    if breathlessness.get():
        symptoms.append("Breathlessness")
    if diarrhoea.get():
        symptoms.append("Diarrhoea")
    if nausea.get():
        symptoms.append("Nausea")
    if vomiting.get():
        symptoms.append("Vomiting")
    if sh_pain.get():
        symptoms.append("Sharp Pain in Abdomen")
    if chest_pain.get():
        symptoms.append("Chest Pain")
    if swelling.get():
        symptoms.append("Swelling")
    if chills.get():
        symptoms.append("Chills/Shivering")
    if pale_skin.get():
        symptoms.append("Pale Skin")
    if symptoms==[]:
        result="No symptoms selected."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in flu) >= 2:
        pd="flu"
        result= "You may have the Flu."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in food_poisoning) >= 2:
        pd="food_poisoning"
        result= "You may have Food Poisoning."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in allergy) >= 2:
        pd="allergy"
        result= "You may have an Allergy."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in common_cold) >= 2:
        pd="common_cold"
        result= "You may have the Common Cold."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in arthritis) >= 2:
        pd="arthritis"
        result= "You may have Arthritis."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in anaemia) >= 2:
        pd="anaemia"
        result= "You may have Anaemia."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in tonsillitis) >= 2:
        pd="tonsillitis"
        result= "You may have Tonsillitis."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in viral_fever) >= 2:
        pd="viral_fever"
        result= "You may have Viral Fever."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in cardiac) >= 2:
        pd="cardiac"
        result= "You may have a Cardiac issue."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in appendicitis) >= 1:
        pd="appendicitis"
        result= "You may have Appendicitis."
        diagnosis_label.config(text=result)
    elif sum(s in symptoms for s in conjunctivitis) >= 1:
        pd="conjunctivitis"
        result= "You may have Conjunctivitis."
        diagnosis_label.config(text=result)
    else:
        result="Unable to diagnose."
        diagnosis_label.config(text=result)
    sym_frame.grid(row=21, column=0, columnspan=2)    
def open_symptoms():
    global diagnosis_label
    global timing
    global sym_frame
    sym_win=tk.Toplevel(window)
    sym_win.title("Symptoms")
    sym_win.geometry("600x700")
    sym_win.configure(bg="#f0f8ff")
    tk.Label(sym_win,text="Select your symptoms:",font=("Verdana",14,"bold"),fg="#003366",bg="#f0f8ff").grid(row=0,
                                                                                                              column=0, columnspan=2)
    tk.Label(sym_win,text="General",font=("Verdana",10,"italic"),fg="#003366",bg="#f0f8ff").grid(row=1, column=0,
                                                                                                  columnspan=2, sticky="w")
    tk.Checkbutton(sym_win, text="Fever", variable=fever,bg="#f0f8ff").grid(row=2, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Cold", variable=cold,bg="#f0f8ff").grid(row=3, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Fatigue", variable=fatigue,bg="#f0f8ff").grid(row=2, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Chills/shivering", variable=chills,bg="#f0f8ff").grid(row=3, column=1, sticky="w", padx=10)
    tk.Label(sym_win,text="Respiratory",font=("Verdana",10,"italic"),fg="#003366",bg="#f0f8ff").grid(row=4, column=0,
                                                                                                      columnspan=2, sticky="w",
                                                                                                        pady=(10,0))
    tk.Checkbutton(sym_win, text="Running Nose", variable=running_nose,bg="#f0f8ff").grid(row=5, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Stuffed Nose", variable=stuffed_nose,bg="#f0f8ff").grid(row=5, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Breathlessness", variable=breathlessness,bg="#f0f8ff").grid(row=6, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Cough", variable=cough,bg="#f0f8ff").grid(row=6, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Excessive Sneezing", variable=excessive_sneezing,bg="#f0f8ff").grid(row=7, column=0,
                                                                                                       columnspan=2, sticky="w", padx=10)
    tk.Label(sym_win,text="Gastrointestinal",font=("Verdana",10,"italic"),fg="#003366",bg="#f0f8ff").grid(row=8, column=0,
                                                                                                           columnspan=2, sticky="w")
    tk.Checkbutton(sym_win, text="Stomach Ache", variable=stomach_ache,bg="#f0f8ff").grid(row=9, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Diarrhoea", variable=diarrhoea,bg="#f0f8ff").grid(row=9, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Sharp pain in abdomen", variable=sh_pain,bg="#f0f8ff").grid(row=10, column=0, columnspan=2,
                                                                                               sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Nausea", variable=nausea,bg="#f0f8ff").grid(row=10, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Vomiting", variable=vomiting,bg="#f0f8ff").grid(row=11, column=0, sticky="w", padx=10)
    tk.Label(sym_win,text="Head, Eyes and Body",font=("Verdana",10,"italic"),fg="#003366",bg="#f0f8ff").grid(row=12, column=0,
                                                                                                              columnspan=2, sticky="w",
                                                                                                                pady=(10,0))
    tk.Checkbutton(sym_win, text="Headache", variable=headache,bg="#f0f8ff").grid(row=13, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Body Ache", variable=body_ache,bg="#f0f8ff").grid(row=13, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Sore Throat", variable=sore_throat,bg="#f0f8ff").grid(row=14, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Rashes", variable=rashes,bg="#f0f8ff").grid(row=14, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Itchiness", variable=itchiness,bg="#f0f8ff").grid(row=15, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Dizziness", variable=dizziness,bg="#f0f8ff").grid(row=15, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Joint Pain", variable=joint_pain,bg="#f0f8ff").grid(row=16, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Irritated Eye", variable=irritated_eye,bg="#f0f8ff").grid(row=16, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Chest Pain", variable=chest_pain,bg="#f0f8ff").grid(row=17, column=0, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Swelling", variable=swelling,bg="#f0f8ff").grid(row=17, column=1, sticky="w", padx=10)
    tk.Checkbutton(sym_win, text="Pale Skin", variable=pale_skin,bg="#f0f8ff").grid(row=18, column=0, sticky="w", padx=10)
    tk.Button(sym_win, text="Diagnose", command=diagnose,bg="#003366", fg="white").grid(row=19, column=0, columnspan=2)
    diagnosis_label=tk.Label(sym_win, text="",font=("Verdana",13,),bg="#f0f8ff",wraplength=400)
    diagnosis_label.grid(row=20, column=0, columnspan=2)
    sym_frame=tk.Frame(sym_win,bg="#f0f8ff")
    tk.Label(sym_frame,text="Do you want to book an appointment?",font=("Verdana",12),bg="#f0f8ff").grid(row=22, column=0,
                                                                                                          columnspan=2, pady=10)
    yn=tk.StringVar()
    tk.Radiobutton(sym_frame, text="Yes", variable=yn, value="yes", bg="#f0f8ff").grid(row=22, column=2, sticky="w")
    tk.Radiobutton(sym_frame, text="No", variable=yn, value="no", bg="#f0f8ff").grid(row=22, column=3, sticky="w")
    global frame
    frame=tk.Frame(sym_win,bg="#f0f8ff")
    def ap():
        if yn.get()=="yes":
            frame.grid(row=23, column=0, columnspan=2)
            tk.Label(frame,text="Select time of appointment:",font=("Verdana",12),bg="#f0f8ff").grid(row=24, column=0)
            timing=tk.StringVar()
            timing.set("Select timing")
            tk.OptionMenu(frame, timing, "7AM-12PM","12PM-5PM","5PM-10PM").grid(row=24, column=1)        
            def co():
                time=timing.get()
                if time=="Select timing":
                    messagebox.showwarning("oops!","Please select a time.")
                    return
                conn=connect()
                cursor=conn.cursor()
                occ=diagnosis_map.get(pd)
                cursor.execute("SELECT Doctor_name FROM doctors WHERE Occupation = %s AND Timing = %s", (occ, time))
                doctor=cursor.fetchone()
                cursor.execute("UPDATE users SET Patient_Record = %s WHERE Patient_name = %s AND Date_Of_Birth = %s",(pd, name_entry.get(),
                                                                                                                       dob_entry.get()))
                conn.commit()
                conn.close()
                messagebox.showinfo("Appointment confirmed!",
                                     f"Your appointment has been booked with {doctor[0]} at {time} for tomorrow!\n"
                                    " Please arrive 10 minutes early and carry your ID. Get well soon!")
            tk.Button(frame,text="Confirm",bg="#003366",fg="white",command=co).grid(row=24, column=3)
        else:
            frame.grid(row=23, column=0, columnspan=2)
            tk.Label(frame,text="Thank you for using our service!",font=("Verdana",12),bg="#f0f8ff").grid(row=24, column=0,
                                                                                                           columnspan=3, pady=10)
    tk.Button(sym_frame,text="Check appointment",bg="#003366",fg="white",command=ap).grid(row=22,column=4)
def user():
    user=name_entry.get()
    dob=dob_entry.get()
    gen=gender.get()
    if user=="" or dob=="" or gen=="":
        messagebox.showwarning("oops!","please type in all the entries.")
    else:
        conn=connect()
        cursor=conn.cursor()
        cursor.execute("SELECT * FROM users WHERE Patient_name = %s AND Date_Of_Birth = %s AND Gender = %s", (user, dob, gen))
        record=cursor.fetchone()
        if record:
            txt.config(text=f"Welcome back {user}! Previously you visited due to {record[4]}")
            open_symptoms()
        else:
            cursor.execute("INSERT INTO users (Patient_name, Date_Of_Birth, Gender) VALUES (%s, %s, %s)", (user, dob, gen))
            txt.config(text=f"Welcome, {user}:) You have been registered successfully!")
            conn.commit()
            cursor.close()
            conn.close()
            open_symptoms()
tk.Button(window, text="Login/Register", command=user).pack()
window.mainloop()