from tkinter import*
from PIL import Image,ImageTk  #PILLOW librabry
from course1 import courseclass 
from tkinter import ttk
from student import Studentclass
from result import resultclass
from report import reportclass
class RMS:
    def __init__(self,root):
        self.root=root
        self.root.title("Student Result Managment System")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="White")
        #====icon====
        self.logo_dash=ImageTk.PhotoImage(file="images/logo_p.png")

        #----tilte-----
        title=Label(self.root,text="Student Result Managment System",padx=15,compound="left",image=self.logo_dash,font=("goudy old style",20,"bold"),bg="#033054",fg="white").place(x=0,y=0,relwidth=1,height=50)
        #====menu=====
        M_Frame=LabelFrame(self.root,text="Menu",font=("time new roman",15),bg="white")
        M_Frame.place(x=10,y=70,width=1340,height=80)

        btn_course=Button(M_Frame,text="Course",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2",command=self.add_course)                           .place(x=20,y=5,width=200,height=40)
        btn_student=Button(M_Frame,text="Students",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2",command=self.add_student)                       .place(x=240,y=5,width=200,height=40)
        btn_result=Button(M_Frame,text="Result",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2",command=self.add_result)                           .place(x=460,y=5,width=200,height=40)
        btn_view=Button(M_Frame,text="View Student Result",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2",command=self.add_report)                .place(x=680,y=5,width=200,height=40)
        btn_logout=Button(M_Frame,text="Logout",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2")                                                   .place(x=900,y=5,width=200,height=40)
        btn_exit=Button(M_Frame,text="Exit",font=("goudy old style",15,"bold"),bg="#0b5377",fg="white",cursor="hand2")                                                       .place(x=1120,y=5,width=200,height=40)
        #=====content_Windwo=====
        self.bg_img=Image.open("images/bg.png")
        self.bg_img=self.bg_img.resize((920,350),Image.LANCZOS) #ANTIALIAS
        self.bg_img=ImageTk.PhotoImage(self.bg_img)
        self.lb2_bg=Label(self.root,image=self.bg_img).place(x=400,y=180,width=920,height=350)
        
        #=====update details=====
        self.courses=Label(self.root,text="Total Courses\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#e43b06",fg="white").place(x=400,y=530,width=300,height=100)
        #self.courses.place(x=400,y=530,width=300,height=100)
        self.Student=Label(self.root,text="Total Students\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#0676ab",fg="white").place(x=710,y=530,width=300,height=100)
        #self.Student.place(x=710,y=530,width=300,height=100)
        self.result=Label(self.root,text="Total Result\n[0]",font=("goudy old style",20),bd=10,relief=RIDGE,bg="#038074",fg="white").place(x=1020,y=530,width=300,height=100)
        #self.result.place(x=1020,y=530,width=300,height=100)

 
        #=====footer====
        footer=Label(self.root,text="SRM-Studnt Managment System\nContact fot any Techical issue:-9921779969",font=("goudy old style",12,"bold"),bg="#262626",fg="white",).pack(side=BOTTOM,fill=X)

    def add_course(self):
      self.new_win=Toplevel(self.root)
      self.new_obj1=courseclass(self.new_win)
    def add_student(self):
      self.new_win=Toplevel(self.root)
      self.new_obj1=Studentclass(self.new_win)  
    def add_result(self):
       self.new_win=Toplevel(self.root)
       self.new_obj1=resultclass(self.new_win)  
    def add_report(self):
       self.new_win=Toplevel(self.root)
       self.new_obj1=reportclass(self.new_win)   
      
if __name__ == "__main__":
    root=Tk()
    obj=RMS(root)
    root.mainloop()    