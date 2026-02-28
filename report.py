from tkinter import*
from PIL import Image,ImageTk  #pillo librabry
from tkinter import ttk,messagebox
import sqlite3
class reportclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managment System")
        self.root.geometry("1200x450+80+100")
        self.root.config(bg="White")
     #========Tittle====
        title=Label(self.root,text="Add Student Result",font=("goudy old style",20,"bold"),bg="#E1C80E",fg="#262626").place(x=10,y=15,width=1180,height=50)
     #========Varibale====
        self.var_id=""
        self.var_roll=StringVar()
        self.var_search=StringVar()
     #======Widget=======
        txt_serch=Label(self.root,text="Search By || Roll No",font=("goudy old style",17,"bold"),bg="white").place(x=150,y=90)


     #=====Enty=========
        self.txt_serch=Entry(self.root,textvariable=self.var_roll,font=("goudy old style",17,"bold"),bg="lightyellow").place(x=400,y=90,width=250,height=30) 
     #=====Result Label=====
        lbl_roll=Label(self.root,text="Roll No",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=150,y=230,width=150,height=50)
        lbl_name=Label(self.root,text="Name",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=300,y=230,width=150,height=50)
        lbl_course=Label(self.root,text="Course",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=450,y=230,width=150,height=50)
        lbl_mark_obt=Label(self.root,text="Marks Obtained",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=600,y=230,width=150,height=50)
        lbl_full_mark=Label(self.root,text="Total Marks",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=750,y=230,width=150,height=50)
        lbl_per=Label(self.root,text="Percentage",font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE).place(x=900,y=230,width=150,height=50)

        self.roll=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.roll.place(x=150,y=280,width=150,height=50)
        self.name=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.name.place(x=300,y=280,width=150,height=50)
        self.course=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.course.place(x=450,y=280,width=150,height=50)
        self.mark_obt=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.mark_obt.place(x=600,y=280,width=150,height=50)
        self.full_mark=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.full_mark.place(x=750,y=280,width=150,height=50)
        self.per=Label(self.root,font=("goudy old style",15,"bold"),bg="white",bd=2,relief=GROOVE)
        self.per.place(x=900,y=280,width=150,height=50)
        #=======Buttton====
        self.serch_btn=Button(self.root,text="Search",font=("goudy old style",17,"bold"),bg="#0676ab",fg="white",cursor="hand2",command=self.search).place(x=690,y=90,width=100,height=30)  
        self.clear_btn=Button(self.root,text="Clear",font=("goudy old style",17,"bold"),bg="#7c7f81",fg="white",cursor="hand2",command=self.clear).place(x=800,y=90,width=100,height=30)  
        self.delet_btn=Button(self.root,text="Delete",font=("goudy old style",17,"bold"),bg="#f2291b",fg="white",cursor="hand2",command=self.delete).place(x=500,y=350,width=100,height=30)
    #=====Function=====
    def search(self):
       con=sqlite3.connect(database="rms.db")
       cur=con.cursor()
       try:
            if self.var_roll.get()=="":
                messagebox.showerror("Error","Please Enter Roll No",parent=self.root)
            else:
                cur.execute("select * from result where roll=? ",(self.var_roll.get(),))
                row=cur.fetchone()
                if row!=None:
                   self.var_id=row[0]
                   self.roll.     config(text=row[1])
                   self.name.     config(text=row[2])
                   self.course.   config(text=row[3])
                   self.mark_obt. config(text=row[4])
                   self.full_mark.config(text=row[5])
                   self.per.      config(text=row[6])
               
                else:
                    messagebox.showerror("Error","Record not found",parent=self.root)     
            #messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
       except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}")  
    def clear(self):
        self.var_id=""
        self.roll.     config(text="")
        self.name.     config(text="")
        self.course.   config(text="")
        self.mark_obt. config(text="")
        self.full_mark.config(text="")
        self.per.      config(text="")   
        self.var_search.set("") 

    def delete (self):
        con=sqlite3.connect(database="rms.db")  
        cur=con.cursor()
        try:
            if self.var_id=="":
                   messagebox("Error","Search Student First",parent=self.root)
            else:
                cur.execute("select * from result where rid=?",(self.var_id,))  
                row=cur.fetchone()
                if row==None:
                     messagebox.showerror("Error","Invalid Student Result ",parent=self.root)  
                else:  
                    op=messagebox.askyesno("confirm","Do you really want to delete?",parent=self.root)  
                    if op==True:
                        cur.execute("delete from result where rid=?",(self.var_id,))
                        con.commit()
                        messagebox.showinfo("Delete","Course Deleted Successfully",parent=self.root)
                        self.clear()
        except Exception as ex:
           messagebox.showerror("ERROR",f"Error due to{str(ex)}")
if __name__=="__main__":
    root=Tk()
    obj=reportclass(root)
    root.mainloop()