
from tkinter import*
from PIL import Image,ImageTk
import time 
from PIL import Image, ImageTk
import tkinter as tk
from time import strftime
from tkinter import messagebox,ttk,Label
import pymysql
#import register_user


class Loginclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Login Window")
        self.root.geometry("1300x7000+0+0")
        self.root.config(bg="white")
        self.root.focus_force()
        

       # self.bg_image = Image.open("b2.png")
       # self.bg_photo = ImageTk.PhotoImage(self.bg_image)

        self.bg_label = Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)
        
     
       #=======Frames=======
        fram1=Frame(self.root,bg="lightblue")
        fram1.place(x=0,y=0,width=550,height=3500)

        fram2=Frame(self.root,bg="lightpink")
        fram2.place(x=550,y=0,width=750,height=3500)

        fram3=Frame(self.root,bg="white")
        fram3.place(x=180,y=150,width=800,height=450)
       #=====Images=====
        # self.clock=ImageTk.PhotoImage(file="")
        #self.var=
        frame5=Frame(self.root,bg="lightpink")
        frame5.place(x=130,y=190,width=300,height=380)
        #fram4=Frame(frame5,bg="#1e1e2f")
        #fram4.place(x=250,y=250,width=300,height=440)
        self.beautiful_clock(frame5)
        title=Label(fram3,text="LOGIN HERE",font=("times new roman",30,"bold"),fg="#00e5ff",bg="white").place(x=300,y=60)
        #===register                                                                
        Reg_email=Label(fram3,text="EMAIL ADDRESS",font=("times new roman",17,"bold"),fg="grey",bg="white").place(x=300,y=130)
        self.Reg_email_Entry=Entry(fram3,font=("times new roman",17,"bold"),bg="lightgrey")
        self.Reg_email_Entry.place(x=300,y=170,width=270)
        #====password====
        self.Reg_pass=Label(fram3,text="PASSWORD",font=("times new roman",17,"bold"),fg="grey",bg="white")
        self.Reg_pass.place(x=300,y=220)
        self.Reg_pass_Entry=Entry(fram3,font=("times new roman",17,"bold"),bg="lightgrey")
        self.Reg_pass_Entry.place(x=300,y=250,width=270)
        #===register                                                                 #4a88d3 #00e5ff
        clock_name=Label(frame5,text="Clock",font=("times new roman",35,"bold"),fg="#00e5ff",bg="#1e1e2f").place(x=95,y=10)
        Account_not=Label(fram3,text="Register New Account?",cursor="hand2",font=("times new roman",13),bg="white",fg="#dd7887",bd=0,command=self.register).place(x=300,y=300)
        #=====Button===
    
        login = Button(
    fram3,
    text="LOGIN",
    command=self.login_button,
    cursor="hand2",
    font=("times new roman",13,"bold"),
    fg="white",
    bg="#dd7887"
    )
        login.place(x=300, y=340, width=100)
    def beautiful_clock(self,parent):
        parent.configure(bg="#1e1e2f")
        

    # Clock label
        clock_label = tk.Label(
        parent,
        font=("Segoe UI", 48, "bold"),
        background="#1e1e2f",#0a8051
        foreground="#00e5ff"
    )
        clock_label.pack(expand=True)

    # Date label
        date_label = tk.Label(
        parent,
        font=("Segoe UI", 14),
        background="#1e1e2f",#1e1e2f
        foreground="#ffffff"
    )
        date_label.pack(pady=(0, 15))

        def update_time():
           
           time_string = strftime("%H:%M:%S")
           date_string = strftime("%A, %d %B %Y")
           clock_label.config(text=time_string)
           date_label.config(text=date_string)
           clock_label.after(1000, update_time)

        update_time()
        #root.mainloop()   

    def login_button(self):
        print("Button click")
        if self.Reg_email_Entry.get()=="" or self.Reg_pass_Entry.get()=="":
            messagebox.showerror("Error","All Field Are Required",parent=self.root)  

    def add_register(self):
        from register import Registerclass
        self.new_win=Toplevel(self.root)
        self.new_obj1=Registerclass(self.new_win)  
    
    def register(self):
        from register import Registerclass
        self.new_win=Toplevel(self.root)
        self.new_obj1=Registerclass(self.new_win)


          
root=Tk()
obj=Loginclass(root)
root.mainloop() 