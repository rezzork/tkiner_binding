from tkinter import Tk, Button,messagebox
root = Tk()
root.geometry('200x200')
def msg():
    messagebox.showwarning("DISPLAY","No VIRUS,dont be worried")
button = Button(root,text='Scan for virus',command=msg)
button.place(x=40,y=80)
root.mainloop()