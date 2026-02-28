from tkinter import*
from PIL import Image,ImageTk
from tkinter import ttk,messagebox
import pymysql

class Registerclass:
    def __init__(self,root):
        self.root=root
        self.root.title("Regisetration Window")
        self.root.geometry("1300x7000+0+0")
        self.root.config(bg="White")
        self.root.focus_force()

        
    #==========bg================
        self.var_security=StringVar()
        self.bg=ImageTk.PhotoImage(file="images/b2.jpg")
        bg=Label(self.root,image=self.bg).place(x=250,y=0,relwidth=1,relheight=1 )
    #=======leftimage===========
        self.left=ImageTk.PhotoImage(file="images/side.png")
        lbg=Label(self.root,image=self.left).place(x=80,y=100,width=400,height=500)
    #========Register frame====
        fram1=Frame(self.root,bg="white")
        fram1.place(x=480,y=100,width=700,height=500)

        Title=Label(fram1,text="REGISTER HERE",font=("times new roman",20,"bold"),bg="white",fg="green").place(x=50,y=30)
        f_name=Label(fram1,text="FIRST NAME",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=50,y=100)
        self.txt_frame=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_frame.place(x=50,y=130,width=250)

        l_name=Label(fram1,text="LAST NAME",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=400,y=100)
        self.txt_Lframe=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_Lframe.place(x=400,y=130,width=250)
        
        contact=Label(fram1,text="CONTACT NO.",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=50,y=190)
        self.txt_Cframe=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_Cframe.place(x=50,y=220,width=250)

        email=Label(fram1,text="EMAIL",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=400,y=190)
        self.txt_Eframe=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_Eframe.place(x=400,y=220,width=250)
        
        security=Label(fram1,text="Select Security Question",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=50,y=270)
        self.txt_S_course=ttk.Combobox(fram1,font=("times new roman",15),state="readonly",justify=CENTER)
        self.txt_S_course['values']=("Select","BirthDate","Birthplace","Petname")
        self.txt_S_course.current(0) 
        self.txt_S_course.place(x=50,y=300,width=250)

        SecurityANS=Label(fram1,text="SECURITY ANSWER",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=400,y=270)
        self.txt_SA_frame=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_SA_frame.place(x=400,y=300,width=250)

        Password=Label(fram1,text="PASSWORD",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=50,y=350)
        self.txt_Pass_frame=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_Pass_frame.place(x=50,y=380,width=250)

        Confirm_pass=Label(fram1,text="CONFIRM PASSWORD",font=("times new roman",15,"bold"),bg="white",fg="grey").place(x=400,y=350)
        self.txt_CP_frame=Entry(fram1,font=("times new roman",15,"bold"),bg="lightgrey")
        self.txt_CP_frame.place(x=400,y=380,width=250)
        
        #self.var_chk=IntVar()
        chk=Checkbutton(fram1,text="I Agree Term & Condtion",onvalue=1,offvalue=0,font=("times new roman",15),bg="white",fg="grey").place(x=50,y=415)

        Reister_Button=Button(fram1,text="REGISTER NOW",font=("times new roman",8,"bold"),bg="green",fg="white",cursor="hand2",command=self.register_data).place(x=250,y=450,width=150,height=40)
        
        Login=Button(self.root,text="Login In",font=("times new roman",18,"bold"),bg="white",fg="grey",bd=0,cursor="hand2",command=self.add_login).place(x=220,y=520)
    def clear(self):
        self.txt_frame.delete(0,END) 
        self.txt_Lframe.delete(0,END) 
        self.txt_Cframe.delete(0,END) 
        self.txt_Eframe.delete(0,END) 
        self.txt_S_course.current(0) 
        self.txt_SA_frame.delete(0,END) 
        self.txt_Pass_frame.delete(0,END) 
        self.txt_CP_frame.current(0,END)  
    def register_data(self):
            if self.txt_frame.get()==""or self.txt_Cframe.get()=="" or self.txt_Eframe.get()=="" or self.txt_S_course.get()=="Select" or self.txt_SA_frame.get()=="" or self.txt_Pass_frame.get()=="" or self.txt_CP_frame.get()=="":
              messagebox.showerror("Error","All Field Fill Required",parent=self.root)
            elif self.txt_Pass_frame.get()!=self.txt_CP_frame.get():
                 messagebox.showerror("Error","Password Are Not Match",parent=self.root)
            else:
                 try:
                      conn=pymysql.connect(host="localhost",user="root",password="",database="employee2")
                      cur=conn.cursor()
                      cur.execute("select * from employee where email=%s",self.txt_Eframe.get())
                      row=cur.fetchone()
                      if row!=None:
                            messagebox.showerror("Success","User Alredy Exist",parent=self.root)    
                      else:  

                        cur.execute("insert into employee(f_name,l_name,contact,email,question,answer,password)" "values(%s,%s,%s,%s,%s,%s,%s)",
                                  (
                                       self.txt_frame.get(),
                                       self.txt_Lframe.get(),
                                       self.txt_Cframe.get(),
                                       self.txt_Eframe.get(),
                                       self.txt_S_course.get(),
                                       self.txt_SA_frame.get(),
                                       self.txt_Pass_frame.get()        
                                  ))
                        conn.commit()
                        conn.close()
                        messagebox.showinfo("Success","Registration Successfull",parent=self.root)
                        self.clear()                 
                 except Exception as ex:
                    messagebox.showerror("Error",f"deu to {str(ex)}",parent=self.root)
                    
                 
                          #self.txt_CP_frame.get()          
    def add_login(self):
        from login_2 import Loginclass
        self.new_win=Toplevel(self.root)
        self.new_obj1=Loginclass(self.new_win)    

if __name__=="__main__":
   root=Tk()
   obj=Registerclass(root)
   root.mainloop()