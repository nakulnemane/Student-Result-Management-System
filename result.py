from tkinter import*
from PIL import Image,ImageTk  #pillo librabry
from tkinter import ttk,messagebox
import sqlite3
class resultclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managment System")
        self.root.geometry("1200x450+80+100")
        self.root.config(bg="White")
        self.root.focus_force()
        #======Variable======
        self.var_roll_no=StringVar()
        self.var_name=StringVar()
        self.var_course=StringVar()
        self.var_marksobt=StringVar()
        self.var_fullmarks=StringVar()
        self.var_per=StringVar()
        self.roll_list=[]
        self.fetch_roll()
        #=====Tittle=====
        title=Label(self.root,text="Add Student Result",font=("goudy old style",20,"bold"),bg="#E1C80E",fg="#262626").place(x=10,y=15,width=1180,height=50)
        #=====Widget=====
        lbl_Selectstd=Label(self.root,text="Select Student",font=("goudy old style",17,"bold"),bg="white")  .place(x=50,y=100)
        lbl_std_name=Label(self.root,text="Name",font=("goudy old style",17,"bold"),bg="white")             .place(x=50,y=160)
        lbl_std_course=Label(self.root,text="Course",font=("goudy old style",17,"bold"),bg="white")         .place(x=50,y=220)
        lbl_std_mark_obt=Label(self.root,text="Mark Obtained",font=("goudy old style",17,"bold"),bg="white").place(x=50,y=280)
        lbl_std_full_mark=Label(self.root,text="Full Marks",font=("goudy old style",17,"bold"),bg="white")  .place(x=50,y=340)
        lbl_std_per=Label(self.root,text="Per %",font=("goudy old style",17,"bold"),bg="white")  .place(x=50,y=400)

        self.txt_student=ttk.Combobox(self.root,textvariable=self.var_roll_no,values=self.roll_list,font=("goudy old style",15,"bold"),state="readonly",justify="center")
        self.txt_student.place(x=280,y=100,width=200)
        self.txt_student.set("select")
        #====Button===
        btn_search=Button(self.root,text="search",font=("goudy old style",17,"bold"),bg="#e43b06",fg="white",cursor="hand2",command=self.search).place(x=490,y=100,width=110,height=28)
        btn_add=Button(self.root,text="submit",font=("time new roman",13),bg="lightgreen",activebackground="lightgreen",cursor="hand2",command=self.add).place(x=300,y=400,width=120,height=35)
        btn_add_clr=Button(self.root,text="clear",font=("time new roman",13),bg="lightgray",activebackground="lightgray",cursor="hand2",command=self.clear).place(x=430,y=400,width=120,height=35)

        #======EntryField======
        txt_name=Entry(self.root ,textvariable=self.var_name,font=("goudy old style",17,"bold"),bg="lightyellow",state="readonly").place(x=280,y=160,width=320) 
        txt_std_course=Entry(self.root ,textvariable=self.var_course,font=("goudy old style",17,"bold"),bg="lightyellow",state="readonly").place(x=280,y=220,width=320) 
        txt_std_mark=Entry(self.root ,textvariable=self.var_marksobt,font=("goudy old style",17,"bold"),bg="lightyellow").place(x=280,y=280,width=320) 
        txt_full_mark=Entry(self.root ,textvariable=self.var_fullmarks,font=("goudy old style",17,"bold"),bg="lightyellow").place(x=280,y=340,width=320)
        txt_per=Entry(self.root ,textvariable=self.var_per,font=("goudy old style",17,"bold"),bg="lightyellow").place(x=130,y=400,width=100)

        #====image====
        self.logo_result=ImageTk.PhotoImage(file="images/result.jpg") 
        self.bg_logoimg=Image.open("images/result.jpg")
        self.bg_logoimg=self.bg_logoimg.resize((500,300),Image.LANCZOS)
        self.bg_logoimg=ImageTk.PhotoImage(self.bg_logoimg)
        self.lbl_img=Label(self.root,image=self.bg_logoimg).place(x=650,y=100,width=500,height=300)
#=========Function=======
    
    def fetch_roll(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute("select roll from student")
            rows=cur.fetchall()
            #v=[]
            if len(rows)>0:
                for row in rows:
                    self.roll_list.append(row[0])
            #print(v)    
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}") 


    def search(self):
        con=sqlite3.connect(database="rms.db")
        cur=con.cursor()
        try:
            cur.execute(f"SELECT name,course FROM student where roll=? ",(self.var_roll_no.get(),))
            row=cur.fetchone()
            if row!=None:
               self.var_name.set(row[0])
               self.var_course.set(row[1])
            else:
                messagebox.showerror("Error","Record not found",parent=self.root)     
            #messagebox.showinfo("Succes","Course Added Successfully",parent=self.root)
        except Exception as ex:
            messagebox.showerror("ERROR",f"Error due to{str(ex)}")  
             
    def add(self):
         con=sqlite3.connect(database="rms.db")  
         cur=con.cursor()
         try:
            if self.var_name.get()=="":
                   messagebox.showerror("Error","Please Search first",parent=self.root)
            else:
                cur.execute("select * from result where roll=? and course=?",(self.var_roll_no.get(),self.var_course.get(),))
                row=cur.fetchone()
                if row!=None:
                    messagebox.showerror("Error","Result already present",parent=self.root)
                else:  
                    sab_per=(int(self.var_marksobt.get())*100)/int(self.var_fullmarks.get())
                    cur.execute("insert into result (roll,name,course,marks_ob,full_marks,per)values(?,?,?,?,?,?)",(
                        self.var_roll_no.get(),
                        self.var_name.get(),
                        self.var_course.get(),
                        self.var_marksobt.get(),
                        self.var_fullmarks.get(),
                        str(sab_per)
                    ))    
                con.commit()
                messagebox.showinfo("Succes","Result Added Successfully",parent=self.root)
         except Exception as ex:
           messagebox.showerror("ERROR",f"Error due to{str(ex)}")
    def clear(self):
        self.var_roll_no.set("Select")
        self.var_name.set("")
        self.var_course.set("")
        self.var_marksobt.set("")
        self.var_fullmarks.set("")
        ##self.txt_description.delete('1.0',END)
        self.txt_coursname.config(state=NORMAL)       
                    

if __name__ == "__main__":
    root=Tk()
    obj=resultclass(root)
    root.mainloop()    