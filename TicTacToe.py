from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk

root = Tk()
root.title("TicTacToe")
root.geometry("1400x800")

window_width = root.winfo_reqwidth()
window_height = root.winfo_reqheight()
print(window_height,window_width)

img = Image.open("tictactoe.png")
img = img.resize((1400,800))
img_1 = ImageTk.PhotoImage(img)
img_label = Label(root,image=img_1)
img_label.place(x=0, y=0, relwidth=1, relheight=1)
# define function to disable all the functions
def disable():
    b1.config(state=DISABLED)
    b2.config(state=DISABLED)
    b3.config(state=DISABLED)

    b4.config(state=DISABLED)
    b5.config(state=DISABLED)
    b6.config(state=DISABLED)

    b7.config(state=DISABLED)
    b8.config(state=DISABLED)
    b9.config(state=DISABLED)

    B1.config(state=DISABLED)
    B2.config(state=DISABLED)
    B3.config(state=DISABLED)

    B4.config(state=DISABLED)
    B5.config(state=DISABLED)
    B6.config(state=DISABLED)

    B7.config(state=DISABLED)
    B8.config(state=DISABLED)
    B9.config(state=DISABLED)

    button1.config(state=DISABLED)
    button2.config(state=DISABLED)
    button3.config(state=DISABLED)

    button4.config(state=DISABLED)
    button5.config(state=DISABLED)
    b6.config(state=DISABLED)

    button7.config(state=DISABLED)
    button8.config(state=DISABLED)
    button9.config(state=DISABLED)



# CHeck if someone wins or not
def win():
    global winner
    winner = False

    if b1['text'] == "X" and b2['text'] == "X" and b3['text'] == "X":
        b1.config(bg="red")
        b1.config(bg="red")
        b1.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe","Hey X,Congrats you won!!")
        disable()
    elif b1['text'] == "X" and b4['text'] == "X" and b7['text'] == "X":
        b1.config(bg="red")
        b4.config(bg="red")
        b7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b2['text'] == "X" and b5['text'] == "X" and b8['text'] == "X":
        b2.config(bg="red")
        b5.config(bg="red")
        b8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b3['text'] == "X" and b6['text'] == "X" and b9['text'] == "X":
        b3.config(bg="red")
        b6.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b4['text'] == "X" and b5['text'] == "X" and b6['text'] == "X":
        b4.config(bg="red")
        b5.config(bg="red")
        b6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b7['text'] == "X" and b8['text'] == "X" and b9["text"] == "X":
        b7.config(bg="red")
        b8.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b1['text'] == "X" and b5['text'] == "X" and b9['text'] == "X":
        b1.config(bg="red")
        b5.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b3['text'] == "X" and b5['text'] == "X" and b7['text'] == "X":
        b3.config(bg="red")
        b5.config(bg="red")
        b7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    #   2nd part checking
    elif B1['text'] == "X" and B2['text']=="X" and B3['text'] == "X":
        B1.config(bg="red")
        B2.config(bg="red")
        B3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B4['text'] == "X" and B5['text']=="X" and B6['text'] == "X":
        B4.config(bg="red")
        B5.config(bg="red")
        B6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B7['text'] == "X" and B8['text']=="X" and B9['text'] == "X":
        B7.config(bg="red")
        B8.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B1['text'] == "X" and B5['text']=="X" and B9['text'] == "X":
        B1.config(bg="red")
        B5.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B3['text'] == "X" and B5['text']=="X" and B7['text'] == "X":
        B3.config(bg="red")
        B5.config(bg="red")
        B7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B1['text'] == "X" and B4['text']=="X" and B7['text'] == "X":
        B1.config(bg="red")
        B4.config(bg="red")
        B7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B2['text'] == "X" and B5['text']=="X" and B8['text'] == "X":
        B2.config(bg="red")
        B5.config(bg="red")
        B8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif B3['text'] == "X" and B6['text']=="X" and B9['text'] == "X":
        B3.config(bg="red")
        B6.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()

    #     3rd part checking
    elif button1['text'] == "X" and button2['text'] == "X" and button3['text'] == "X":
        button1.config(bg="red")
        button2.config(bg="red")
        button3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button4['text'] == "X" and button5['text'] == "X" and button6['text'] == "X":
        button4.config(bg="red")
        button5.config(bg="red")
        button6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button7['text'] == "X" and button8['text'] == "X" and button9['text'] == "X":
        button7.config(bg="red")
        button8.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button1['text'] == "X" and button5['text'] == "X" and button9['text'] == "X":
        button1.config(bg="red")
        button5.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button3['text'] == "X" and button5['text'] == "X" and button7['text'] == "X":
        button3.config(bg="red")
        button5.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button1['text'] == "X" and button4['text'] == "X" and button7['text'] == "X":
        button1.config(bg="red")
        button4.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button2['text'] == "X" and button5['text'] == "X" and button8['text'] == "X":
        button2.config(bg="red")
        button5.config(bg="red")
        button8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif button3['text'] == "X" and button6['text'] == "X" and button9['text'] == "X":
        button3.config(bg="red")
        button6.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    # within all three parts winner conditions
    elif b1["text"] == "X" and B1['text'] == "X" and button1['text'] == "X":
        b1.config(bg="red")
        B1.config(bg="red")
        button1.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b2["text"] == "X" and B2['text'] == "X" and button2['text'] == "X":
        b2.config(bg="red")
        B2.config(bg="red")
        button2.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b3["text"] == "X" and B3['text'] == "X" and button3['text'] == "X":
        b3.config(bg="red")
        B3.config(bg="red")
        button3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b4["text"] == "X" and B4['text'] == "X" and button4['text'] == "X":
        b4.config(bg="red")
        B4.config(bg="red")
        button4.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b5["text"] == "X" and B5['text'] == "X" and button5['text'] == "X":
        b5.config(bg="red")
        B5.config(bg="red")
        button5.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b6["text"] == "X" and B6['text'] == "X" and button6['text'] == "X":
        b6.config(bg="red")
        B6.config(bg="red")
        button6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b7["text"] == "X" and B7['text'] == "X" and button7['text'] == "X":
        b7.config(bg="red")
        B7.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b8["text"] == "X" and B8['text'] == "X" and button8['text'] == "X":
        b8.config(bg="red")
        B8.config(bg="red")
        button8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()
    elif b9["text"] == "X" and B9['text'] == "X" and button9['text'] == "X":
        b9.config(bg="red")
        B9.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey X,Congrats you won!!")
        disable()




#     check for O's winner
    elif b1['text'] == "O" and b2['text'] == "O" and b3['text'] == "O":
        b1.config(bg="red")
        b1.config(bg="red")
        b1.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe","Hey O,Congrats you won!!")
        disable()
    elif b1['text'] == "O" and b4['text'] == "O" and b7['text'] == "O":
        b1.config(bg="red")
        b4.config(bg="red")
        b7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b2['text'] == "O" and b5['text'] == "O" and b8['text'] == "O":
        b2.config(bg="red")
        b5.config(bg="red")
        b8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b3['text'] == "O" and b6['text'] == "O" and b9['text'] == "O":
        b3.config(bg="red")
        b6.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b4['text'] == "O" and b5['text'] == "O" and b6['text'] == "O":
        b4.config(bg="red")
        b5.config(bg="red")
        b6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b7['text'] == "O" and b8['text'] == "O" and b9["text"] == "O":
        b7.config(bg="red")
        b8.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b1['text'] == "O" and b5['text'] == "O" and b9['text'] == "O":
        b1.config(bg="red")
        b5.config(bg="red")
        b9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b3['text'] == "O" and b5['text'] == "O" and b7['text'] == "O":
        b3.config(bg="red")
        b5.config(bg="red")
        b7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    # check for '0' in 2nd part
    elif B1['text'] == "O" and B2['text'] == "O" and B3['text'] == "O":
        B1.config(bg="red")
        B2.config(bg="red")
        B3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B4['text'] == "O" and B5['text'] == "O" and B6['text'] == "O":
        B4.config(bg="red")
        B5.config(bg="red")
        B6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B7['text'] == "O" and B8['text'] == "O" and B9['text'] == "O":
        B7.config(bg="red")
        B8.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B1['text'] == "O" and B5['text'] == "O" and B9['text'] == "O":
        B1.config(bg="red")
        B5.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B3['text'] == "O" and B5['text'] == "O" and B7['text'] == "O":
        B3.config(bg="red")
        B5.config(bg="red")
        B7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B1['text'] == "O" and B4['text'] == "O" and B7['text'] == "O":
        B1.config(bg="red")
        B4.config(bg="red")
        B7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B2['text'] == "O" and B5['text'] == "O" and B8['text'] == "O":
        B2.config(bg="red")
        B5.config(bg="red")
        B8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif B3['text'] == "O" and B6['text'] == "O" and B9['text'] == "O":
        B3.config(bg="red")
        B6.config(bg="red")
        B9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()

    #     3rd part checking
    elif button1['text'] == "O" and button2['text'] == "O" and button3['text'] == "O":
        button1.config(bg="red")
        button2.config(bg="red")
        button3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button4['text'] == "O" and button5['text'] == "O" and button6['text'] == "O":
        button4.config(bg="red")
        button5.config(bg="red")
        button6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button7['text'] == "O" and button8['text'] == "O" and button9['text'] == "O":
        button7.config(bg="red")
        button8.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button1['text'] == "O" and button5['text'] == "O" and button9['text'] == "O":
        button1.config(bg="red")
        button5.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button3['text'] == "O" and button5['text'] == "O" and button7['text'] == "O":
        button3.config(bg="red")
        button5.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button1['text'] == "O" and button4['text'] == "O" and button7['text'] == "O":
        button1.config(bg="red")
        button4.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button2['text'] == "O" and button5['text'] == "O" and button8['text'] == "O":
        button2.config(bg="red")
        button5.config(bg="red")
        button8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif button3['text'] == "O" and button6['text'] == "O" and button9['text'] == "O":
        button3.config(bg="red")
        button6.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    # within all three parts winner conditions
    elif b1["text"] == "O" and B1['text'] == "O" and button1['text'] == "O":
        b1.config(bg="red")
        B1.config(bg="red")
        button1.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b2["text"] == "O" and B2['text'] == "O" and button2['text'] == "O":
        b2.config(bg="red")
        B2.config(bg="red")
        button2.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b3["text"] == "O" and B3['text'] == "O" and button3['text'] == "O":
        b3.config(bg="red")
        B3.config(bg="red")
        button3.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b4["text"] == "O" and B4['text'] == "O" and button4['text'] == "O":
        b4.config(bg="red")
        B4.config(bg="red")
        button4.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b5["text"] == "O" and B5['text'] == "O" and button5['text'] == "O":
        b5.config(bg="red")
        B5.config(bg="red")
        button5.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b6["text"] == "O" and B6['text'] == "O" and button6['text'] == "O":
        b6.config(bg="red")
        B6.config(bg="red")
        button6.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b7["text"] == "O" and B7['text'] == "O" and button7['text'] == "O":
        b7.config(bg="red")
        B7.config(bg="red")
        button7.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b8["text"] == "O" and B8['text'] == "O" and button8['text'] == "O":
        b8.config(bg="red")
        B8.config(bg="red")
        button8.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()
    elif b9["text"] == "O" and B9['text'] == "O" and button9['text'] == "O":
        b9.config(bg="red")
        B9.config(bg="red")
        button9.config(bg="red")
        winner = True
        messagebox.showinfo("TicTacToe", "Hey O,Congrats you won!!")
        disable()

    if count == 27 and winner == False:
        messagebox.showinfo("TicTacToe","No body wins, it's a tie!!")
# Button clicked functions
clicked = True
count = 0
def b_click(b):
    global clicked,count
    if b['text']==" " and clicked==True: # it is same as b.config(text="")
        b["text"] = "X"
        clicked = False
        count += 1
        win()
    elif  b['text']==" " and clicked==False:
        b["text"] = "O"
        clicked = True
        count += 1
        win()
    else:
        messagebox.showerror("TIcTacToe","Hey! This box has been filled\nChoose Another one")

def reset():
    global b1,b2,b3,b4,b5,b6,b7,b8,b9
    global B1,B2,B3,B4,B5,B6,B7,B8,B9
    global button1,button2,button3,button4,button5,button6,button7,button8,button9
    global clicked,count
    clicked = True
    count = 0

    # Defining buttons
    # First part
    b1 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b1))
    b2 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b2))
    b3 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b3))

    b4 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b4))
    b5 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b5))
    b6 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b6))

    b7 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b7))
    b8 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b8))
    b9 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(b9))

    # Second
    B1 = Button(root,text=" ",font=("Helvetica",20),width=4, height=1,bg="sky blue",command=lambda:b_click(B1))
    B2 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                command=lambda: b_click(B2))
    B3 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                command=lambda: b_click(B3))

    B4 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1,bg="sky blue",
                command=lambda: b_click(B4))
    B5 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                command=lambda: b_click(B5))
    B6 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                command=lambda: b_click(B6))

    B7 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                command=lambda: b_click(B7))
    B8 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                command=lambda: b_click(B8))
    B9 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                command=lambda: b_click(B9))

    # third One
    button1 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                command=lambda: b_click(button1))
    button2 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button2))
    button3 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button3))

    button4 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button4))
    button5 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button5))
    button6 = Button(root, text=" ", font=("Helvetica", 20), width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button6))

    button7 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button7))
    button8 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                  command=lambda: b_click(button8))
    button9 = Button(root, text=" ", font=("Helvetica", 20),width=4, height=1, bg="sky blue",
                     command=lambda: b_click(button9))

    # Grid buttons on the screen
    # first part
    b1.grid(row=0,column=0)
    b2.grid(row=0,column=1)
    b3.grid(row=0,column=2)

    b4.grid(row=1,column=0)
    b5.grid(row=1,column=1)
    b6.grid(row=1,column=2)

    b7.grid(row=2,column=0)
    b8.grid(row=2,column=1)
    b9.grid(row=2,column=2)
    # second part
    B1.grid(row=4,column=5)
    B2.grid(row=4,column=6)
    B3.grid(row=4,column=7)

    B4.grid(row=5, column=5)
    B5.grid(row=5, column=6)
    B6.grid(row=5, column=7)

    B7.grid(row=6, column=5)
    B8.grid(row=6, column=6)
    B9.grid(row=6, column=7)
#   Third part
    button1.grid(row=7,column=9)
    button2.grid(row=7, column=10)
    button3.grid(row=7, column=11)

    button4.grid(row=8, column=9)
    button5.grid(row=8, column=10)
    button6.grid(row=8, column=11)

    button7.grid(row=9, column=9)
    button8.grid(row=9, column=10)
    button9.grid(row=9, column=11)

# Create a menu
my_menu = Menu(root)
root.config(menu=my_menu)

# create options menu
options_menu = Menu(my_menu,tearoff=False)
my_menu.add_cascade(label="OPTIONS",menu=options_menu)
options_menu.add_command(label="Reset game",command=reset)
reset()
root.mainloop()