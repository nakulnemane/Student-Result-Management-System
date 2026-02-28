from tkinter import*
from PIL import Image,ImageTk  #pillo librabry
from tkinter import ttk,messagebox
import sqlite3
#from dashboard import RMS

class courseclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managment System")
        self.root.geometry("1200x450+80+100")
        self.root.config(bg="White")
        self.root.focus_force()

        #=====Tittle=====
        title=Label(self.root,text="Course Details Management",font=("goudy old style",20,"bold"),bg="#033054",fg="white").place(x=10,y=15,width=1180,height=35)
        #=====variable====
        self.var_course=StringVar()
        self.var_duration=StringVar()
        self.var_charges=StringVar()
        #=====widget=====
        lbl_coursname=Label(self.root ,text="Course Name",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=60)
        lbl_duration=Label(self.root,text="Duration",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=100)
        lbl_charges=Label(self.root,text="Charges",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=140)
        lbl_description=Label(self.root,text="Description",font=("goudy old style",15,"bold"),bg="white").place(x=10,y=180)
        #====EntryField====== 
        self.txt_coursname=Entry(self.root ,textvariable=self.var_course,font=("goudy old style",15,"bold"),bg="lightyellow")
        self.txt_coursname.place(x=150,y=60,width=200) 
        txt_duration=Entry(self.root,textvariable=self.var_duration,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=150,y=100,width=200)
        txt_charges=Entry(self.root,textvariable=self.var_charges,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=150,y=140,width=200)
        self.txt_description=Text(self.root,font=("goudy old style",15,"bold"),bg="lightyellow")
        self.txt_description.place(x=150,y=180,width=500,height=200)

        #====Butttons
        self.but_add=Button(self.root,text="add",font=("goudy old style",15,"bold"),bg="#e43b06",fg="white",cursor="hand2",command=self.add)
        self.but_add.place(x=150,y=400,width=110,height=40)
        self.but_update=Button(self.root,text="Update",font=("goudy old style",15,"bold"),bg="#0676ab",fg="white",cursor="hand2",command=self.update)
        self.but_update.place(x=270,y=400,width=110,height=40)#x=150+120=270
        self.but_Delete=Button(self.root,text="Delete",font=("goudy old style",15,"bold"),bg="#038074",fg="white",cursor="hand2",command=self.delete)
        self.but_Delete.place(x=390,y=400,width=110,height=40)
        self.but_clear=Button(self.root,text="Clear",font=("goudy old style",15,"bold"),bg="#607b8d",fg="white",cursor="hand2",command=self.clear)
        self.but_clear.place(x=510,y=400,width=110,height=40)
        #=====search panel====
        self.var_search=StringVar()
        lbl_search_coursname=Label(self.root ,text="Course Name",font=("goudy old style",15,"bold"),bg="white").place(x=720,y=60)
        txt_search_coursname=Entry(self.root ,textvariable=self.var_search,font=("goudy old style",15,"bold"),bg="lightyellow").place(x=870,y=60,width=180) 
        but_searchadd=Button(self.root,text="Search",font=("goudy old style",15,"bold"),bg="#e43b06",fg="white",cursor="hand2",command=self.search).place(x=1070,y=60,width=120,height=28)
        #====content====
        self.c_Frame=Frame(self.root,bd=2,relief=RIDGE)
        self.c_Frame.place(x=720,y=100,width=470,height=340)

        Scrolly=Scrollbar(self.c_Frame,orient=VERTICAL)
        Scrollx=Scrollbar(self.c_Frame,orient=HORIZONTAL)

        self.CourseTable=ttk.Treeview(self.c_Frame,columns=("cid","name","duration","charges","description"),xscrollcommand=Scrollx.set,yscrollcommand=Scrolly.set)
        Scrollx.pack(side=BOTTOM,fill=X)
        Scrolly.pack(side=RIGHT,fill=Y)

        Scrollx.config(command=self.CourseTable.xview)
        Scrolly.config(command=self.CourseTable.yview)

        self.CourseTable.heading("cid",text="Course ID")
        self.CourseTable.heading("name",text="Name")
        self.CourseTable.heading("duration",text="Duration")
        self.CourseTable.heading("charges",text="Charges")
        self.CourseTable.heading("description",text="Descripton")
        self.CourseTable["show"]="headings  "
        self.CourseTable.column("cid",width=50)
        self.CourseTable.column("name",width=100)
        self.CourseTable.column("duration",width=100)
        self.CourseTable.column("charges",width=100)
        self.CourseTable.column("description",width=150)
        self.CourseTable.pack(fill=BOTH,expand=1)
        self.CourseTable.bind("<ButtonRelease-1>",self.get_data)#bind help to get data and update
        self.show()
#======================================================================
    def delete (self):
        con=sqlite3.connect(database="rms.db")  
        cur=con.cursor()
        try:
            if self.var_course.get()=="":
                   messagebox("Error"," Course Name Alredy Present",parent=self.root)
            else:
                cur.execute("select * from course where course=?",(self.var_course.get(),))  
                row=cur.fetchone()
                if row==None:
                     messagebox.showerror("Error","Please select course from list first ",parent=self.root)  
                else:  
                    op=messagebox.askyesno("confirm","Do you really want to delete?",parent=self.root)  
                    if op==True:
                        cur.execute("delete from course where course=?",(self.var_course.get(),))
                        con.commit()
                        messagebox.showinfo("Delete","Course Deleted Successfully",parent=self.root)
                        self.clear()
        except Exception as ex:
           messagebox.showerror("ERROR",f"Error due to{str(ex)}")
        
    def clear(self):
        self.var_course.set("")
        self.var_duration.set("")
        self.var_charges.set("")
        self.var_search.set("")
        self.txt_description.delete('1.0',END)
        self.txt_coursname.config(state=NORMAL)
    

    def get_data(self,ev):
        self.txt_coursname.config(state='readonly')
        r=self.CourseTable.focus()
        content=self.CourseTable.item(r)
        row=content["values"]
        #print(row)
        self.var_course.set(row[1])
        self.var_duration.set(row[2])
        self.var_charges.set(row[3])
        self.txt_description.delete('1.0',END)
        self.txt_description.insert(END,row[4])
    def add(self):
         con=sqlite3.connect(database="rms.db")  
         cur=con.cursor()
         try:
            if self.var_course.get()=="":
                   messagebox("Error"," Course Name Alredy Present",parent=self.root)
            else:
                cur.execute("insert into course (course,duration,charges,description)values(?,?,?,?)",(
                        self.var_course.get(),
                        self.var_duration.get(),
                        self.var_charges.get(),
                        self.txt_description.get("1.0",END)
                    ))    
                con.commit()
                self.show()
                messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
         except Exception as ex:
           messagebox.showerror("ERROR",f"Error due to{str(ex)}")
           
    def update(self):
         con=sqlite3.connect(database="rms.db")  
         cur=con.cursor()
         try:
            if self.var_course.get()=="":
                   messagebox("Error"," Course Name Alredy Present",parent=self.root)
            else:
                cur.execute("select * from course where course=?",(self.var_course.get(),))  
                row=cur.fetchone()
                if row==None:
                     messagebox.showerror("Error","Select course from list ",parent=self.root)  
                else:           
                    cur.execute("update course set duration=?,charges=?,description=? where course=?",(
                        self.var_duration.get(),
                        self.var_charges.get(),
                        self.txt_description.get("1.0",END),
                        self.var_course.get(),
                    ))    
                    con.commit()
                    messagebox.showinfo("Succes","Course update Successfully",parent=self.root)
                    self.show()
                    
         except Exception as ex:
             messagebox.showerror("ERROR",f"Error due to{str(ex)}")
    def show(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute("SELECT * FROM course ")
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
            cur.execute(f"SELECT * FROM course where course LIKE '%{self.var_search.get()}%'")
            rows=cur.fetchall()
            self.CourseTable.delete(*self.CourseTable.get_children())
            for row in rows:
                self.CourseTable.insert('',END,values=row)
            #messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}")                     
    
if __name__ == "__main__":
    root=Tk()
    obj=courseclass(root)
    root.mainloop()            