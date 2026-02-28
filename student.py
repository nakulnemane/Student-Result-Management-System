from tkinter import*
from PIL import Image,ImageTk  #pillo librabry
from tkinter import ttk,messagebox
import sqlite3

class Studentclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managment System")
        self.root.geometry("1200x450+80+100")
        self.root.config(bg="White")
        self.root.focus_force()

        #=====Tittle========
        title=Label(self.root,text="Manage Student Details",font=("goudy old style",20,"bold"),bg="#033054",fg="white").place(x=10,y=15,width=1180,height=35)
        #=====variable======
        self.var_rollno=StringVar()
        self.var_name=StringVar()
        self.var_email=StringVar()
        self.var_gender=StringVar()
        self.var_contact=StringVar()
        self.var_dob=StringVar()
        self.var_course=StringVar()
        self.var_a_date=StringVar()
        self.var_state=StringVar()
        self.var_city=StringVar()
        self.var_pin=StringVar()
        #=====widget========
        #=====column 1======
        lbl_RollNo=Label(self.root ,text="Roll No",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=60)
        lbl_Name=Label(self.root,text="Name",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=100)
        lbl_Email=Label(self.root,text="Email",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=140)
        lbl_Gender=Label(self.root,text="Gender",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=180)
        lbl_state=Label(self.root,text="State",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=220)
        txt_state=Entry(self.root,textvariable=self.var_state,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=150,y=220,width=130)
        lbl_city=Label(self.root,text="City",font=("goudy old style",15,"bold"),bg="white").place(x=290,y=220)
        txt_city=Entry(self.root,textvariable=self.var_city,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=350,y=220,width=130)
        lbl_pin=Label(self.root,text="Pin",font=("goudy old style",15,"bold"),bg="white").place(x=490,y=220)
        txt_pin=Entry(self.root,textvariable=self.var_pin,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=530,y=220,width=130)
        lbl_address=Label(self.root,text="Address",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=260)

        ##lbl_city=Label(self.root,text="City",font=("goudy old style",15,"bold"),bg="lightyellow").place(x=240,y=220)
        ##lbl_pin=Label(self.root,text="Pin",font=("goudy old style",15,"bold"),bg="lightyellow").place(x=450,y=220)
        #======column2========
        lbl_dob=Label(self.root ,text="D.O.B",font=("goudy old style",15,"bold"),bg="white").place(x=360,y=60)
        lbl_contact=Label(self.root,text="Contact",font=("goudy old style",15,"bold"),bg="white").place(x=360,y=100)
        lbl_admission=Label(self.root,text="Admission",font=("goudy old style",15,"bold"),bg="white").place(x=360,y=140)
        lbl_course=Label(self.root,text="Course",font=("goudy old style",15,"bold"),bg="white").place(x=360,y=180)
        #====EntryField====== 
        self.txt_RollNo=Entry(self.root ,textvariable=self.var_rollno,font=("goudy old style",15,"bold"),bg="lightyellow")
        self.txt_RollNo.place(x=150,y=60,width=200)
        txt_name=Entry(self.root,textvariable=self.var_name,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=150,y=100,width=200)
        txt_Email=Entry(self.root,textvariable=self.var_email,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=150,y=140,width=200)
        self.txt_gender=ttk.Combobox(self.root,textvariable=self.var_gender,values=("Select","male","Female","Others"),font=("goudy old style",15,"bold"),state="readonly",justify="center")
        self.txt_gender.place(x=150,y=180,width=200)
        self.txt_gender.current(0)
        self.txt_address=Text(self.root,font=("goudy old style",15,"bold"),bg="lightyellow")
        self.txt_address.place(x=150,y=260,width=540,height=100)
        
        #====column2===entryfield2======
        ##====function also colling=====
        self.course_list=[]
        
        self.fetch_course()
        self.txt_dob=Entry(self.root ,textvariable=self.var_dob,font=("goudy old style",15,"bold"),bg="lightyellow")
        self.txt_dob.place(x=480,y=60,width=200) 
        txt_contact=Entry(self.root,textvariable=self.var_contact,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=480,y=100,width=200)
        txt_admission=Entry(self.root,textvariable=self.var_a_date,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=480,y=140,width=200)
        self.txt_course=ttk.Combobox(self.root,textvariable=self.var_course,values=self.course_list,font=("goudy old style",15,"bold"),state="readonly",justify="center")
        self.txt_course.place(x=480,y=180,width=200)
        self.txt_course.set("select")
        ##self.txt_city=Entry(self.root,textvariable=self.var_city,font=("goudy old style",13,"bold"),bg="lightyellow").place(x=280,y=220,width=150)
        ##self.txt_pin=Entry(self.root,textvariable=self.var_pin,font=("goudy old style",13,"bold"),bg="lightyellow").place(x=520,y=220,width=130)

        #====Butttons========
        self.but_add=Button(self.root,text="add",font=("goudy old style",15,"bold"),bg="#e43b06",fg="white",cursor="hand2",command=self.add)
        self.but_add.place(x=150,y=400,width=110,height=40)
        self.but_update=Button(self.root,text="Update",font=("goudy old style",15,"bold"),bg="#0676ab",fg="white",cursor="hand2",command=self.update)
        self.but_update.place(x=270,y=400,width=110,height=40)#x=150+120=270
        self.but_Delete=Button(self.root,text="Delete",font=("goudy old style",15,"bold"),bg="#038074",fg="white",cursor="hand2",command=self.delete)
        self.but_Delete.place(x=390,y=400,width=110,height=40)
        self.but_clear=Button(self.root,text="Clear",font=("goudy old style",15,"bold"),bg="#607b8d",fg="white",cursor="hand2",command=self.clear)
        self.but_clear.place(x=510,y=400,width=110,height=40)
        #========searchpanel======
        self.var_search=StringVar()
        lbl_search_Rollno=Label(self.root ,text="Roll No",font=("goudy old style",15,"bold"),bg="white").place(x=720,y=60)
        txt_search_Rollno=Entry(self.root ,textvariable=self.var_search,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=870,y=60,width=180) 
        but_searchadd=Button(self.root,text="Search",font=("goudy old style",15,"bold"),bg="#e43b06",fg="white",cursor="hand2",command=self.search).place(x=1070,y=60,width=120,height=28)
        #========content==========
        self.c_Frame=Frame(self.root,bd=2,relief=RIDGE)
        self.c_Frame.place(x=720,y=100,width=470,height=340)

        Scrolly=Scrollbar(self.c_Frame,orient=VERTICAL)
        Scrollx=Scrollbar(self.c_Frame,orient=HORIZONTAL)

        self.CourseTable=ttk.Treeview(self.c_Frame,columns=("roll","name","email","gender","dob","contact","admission","course","state","city","pin","address"),xscrollcommand=Scrollx.set,yscrollcommand=Scrolly.set)
        Scrollx.pack(side=BOTTOM,fill=X)
        Scrolly.pack(side=RIGHT,fill=Y)

        Scrollx.config(command=self.CourseTable.xview)
        Scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("roll",text="ROLL")
        self.CourseTable.heading("name",text="Name")
        self.CourseTable.heading("email",text="Email")
        self.CourseTable.heading("gender",text="Gender")
        self.CourseTable.heading("dob",text="DOB")
        self.CourseTable.heading("contact",text="Contact")
        self.CourseTable.heading("admission",text="Admission")
        self.CourseTable.heading("course",text="Course")
        self.CourseTable.heading("state",text="State")
        self.CourseTable.heading("city",text="City")
        self.CourseTable.heading("pin",text="Pin")
        self.CourseTable.heading("address",text="Address")

        self.CourseTable["show"]="headings"
        self.CourseTable.column("roll",width=50)
        self.CourseTable.column("name",width=100)
        self.CourseTable.column("email",width=100)
        self.CourseTable.column("gender",width=100)
        self.CourseTable.column("dob",width=150)
        self.CourseTable.column("contact",width=150)
        self.CourseTable.column("admission",width=150)
        self.CourseTable.column("course",width=150)
        self.CourseTable.column("state",width=150)
        self.CourseTable.column("city",width=150)
        self.CourseTable.column("pin",width=150)
        self.CourseTable.column("address",width=150)
        self.CourseTable.pack(fill=BOTH,expand=1)
        self.CourseTable.bind("<ButtonRelease-1>",self.get_data)#bind help to get data and update
        self.show()
        #self.fetch_course()
#======================================================================
    def delete (self):    #####working on delete  part remaini=======
        con=sqlite3.connect(database="rms.db")  
        cur=con.cursor()
        try:
            if self.var_rollno.get()=="":
                   messagebox.showerror("Error","RollNo. should be required ",parent=self.root)
            else:
                cur.execute("select * from student where roll=?",(self.var_rollno.get(),))  
                row=cur.fetchone()
                if row==None:
                     messagebox.showerror("Error","Please select student from list first ",parent=self.root)  
                else:  
                    op=messagebox.askyesno("confirm","Do you really want to delete?",parent=self.root)  
                    if op==True:
                        cur.execute("delete from student where roll=?",(self.var_rollno.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Student Details Deleted Successfully",parent=self.root)
                        self.clear()
        except Exception as ex:
           messagebox.showerror("ERROR",f"Error due to{str(ex)}")
        
    def clear(self):
        self.var_rollno.set(""),
        self.var_name.set(""),
        self.var_email.set(""),
        self.var_gender.set("Select"),
        self.var_dob.set(""),
        self.var_contact.set(""),
        self.var_a_date.set(""),
        self.var_course.set("Select"),
        self.var_state.set(""),
        self.var_city.set(""),
        self.var_pin.set(""),
        self.txt_address.delete("1.0",END)
        self.txt_RollNo.config(state=NORMAL)
    

    def get_data(self,ev):
        self.txt_RollNo.config(state='readonly')
        self.txt_RollNo
        r=self.CourseTable.focus()
        content=self.CourseTable.item(r)
        row=content["values"]
        #print(row)
        self.var_rollno.set(row[0]),
        self.var_name.set(row[1]),
        self.var_email.set(row[2]),
        self.var_gender.set(row[3]),
        self.var_dob.set(row[4]),
        self.var_contact.set(row[5]),
        self.var_a_date.set(row[6]),
        self.var_course.set(row[7]),
        self.var_state.set(row[8]),
        self.var_city.set(row[9]),
        self.var_pin.set(row[10]),
        self.txt_address.delete("1.0",END)
        self.txt_address.insert(END,row[11])
       
        
    def add(self):
         con=sqlite3.connect(database="rms.db")
         cur=con.cursor()
         try:
             if self.var_rollno.get() == "":
                messagebox.showerror("Error","RollNumber should be required",parent=self.root)
             else: 
                 cur.execute("SELECT * FROM student WHERE roll=?",(self.var_rollno.get(),)) 
                 row=cur.fetchone()
                 if row!=None:
                     messagebox.showerror("Error","RollNo already present",parent=self.root)
                 else:
                     cur.execute("INSERT INTO student(roll,name,email,gender,dob,contact,admission,course,state,city,pin,address) values(?,?,?,?,?,?,?,?,?,?,?,?)",(
                         self.var_rollno.get(),
                         self.var_name.get(),
                         self.var_email.get(),
                         self.var_gender.get(),
                         self.var_dob.get(),
                         self.var_contact.get(),
                         self.var_a_date.get(),
                         self.var_course.get(),
                         self.var_state.get(),
                         self.var_city.get(),
                         self.var_pin.get(),
                         self.txt_address.get("1.0",END)
                     ))  
                     con.commit()
                     self.show()
                     messagebox.showerror("Sucess","Student Added Succesfully",parent=self.root) 
         except Exception as ex:
             messagebox.showerror(f"Error",f"Error due to {str(ex)}")
         finally:
             con.close()    
               
           
    def update(self):
         con=sqlite3.connect(database="rms.db")  
         cur=con.cursor()
         try:
            if self.var_rollno.get()==" ":
                   messagebox("Error"," RollNo. should be required",parent=self.root)
            else:
                cur.execute("select * from student where roll=?",(self.var_rollno.get(),))  
                row=cur.fetchone()
                if row==None:
                     messagebox.showerror("Error","Select student from list ",parent=self.root)  
                else:           
                    cur.execute("update student set name=?,email=?,gender=?,dob=?,contact=?,admission=?,course=?,state=?,city=?,pin=?,address=? where roll=?",(
                        self.var_name.get(),
                        self.var_email.get(),
                        #self.var_gmail.get(),
                        self.var_gender.get(),
                        self.var_dob.get(),
                        self.var_contact.get(),
                        self.var_a_date.get(),
                        self.var_course.get(),
                        self.var_state.get(),
                        self.var_city.get(),
                        self.var_pin.get(),
                        self.txt_address.get("1.0",END),
                        self.var_rollno.get()
                    ))    
                    con.commit()
                    messagebox.showinfo("Succes","Student details update Successfully",parent=self.root)
                    #self.show()
                    
         except Exception as ex:
             messagebox.showerror("ERROR",f"Error due to{str(ex)}")

    def fetch_course(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute("select course from course")
            rows=cur.fetchall()
            #v=[]
            if len(rows)>0:
                for row in rows:
                    self.course_list.append(row[0])
            #print(v)    
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}") 

    def show(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute("SELECT * FROM student ")
            rows=cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('',END,values=row)
            messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}")     
    def search(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute(f"SELECT * FROM student where roll=? ",(self.var_search.get(),))
            row=cur.fetchone()
            if row!=None:
               self.CourseTable.delete(*self.CourseTable.get_children())
              
               self.CourseTable.insert('',END,values=row)
            else:
                messagebox.showerror("Error","Record not found",parent=self.root)     
            #messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}")                     
    
if __name__ == "__main__":
    root=Tk()
    obj=Studentclass(root)
    root.mainloop()            