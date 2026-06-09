#Python Tkinter GUI for tic tac toe gamwe
import tkinter as tk
import tkinter.messagebox
from unicodedata import digit
root = tk.Tk()
root.title("TIC-TAC-TOE")
digits=[1,2,3,4,5,6,7,8,9]
mark=("")
count=0
panels = ['panel'] + [None] * 9
def checker(digit):
    global mark,count,digits
    if digit not in digits:
        tkinter.messagebox.showinfo("Invalid Move")
        return

    # determine mark
    if count % 2 == 0:
        mark = "X"
    else:
        mark = "O"

    # place mark
    count += 1
    try:
        if panels[digit] is not None:
            panels[digit].config(text=mark)
    except Exception:
        pass

    # remove available digit
    digits.remove(digit)

    def win():
        if panels[1]['text']==panels[2]['text']==panels[3]['text']!="":
            return panels[1]['text']
        if panels[4]['text']==panels[5]['text']==panels[6]['text']!="":
            return panels[4]['text']
        if panels[7]['text']==panels[8]['text']==panels[9]['text']!="":
            return panels[7]['text']
        if panels[1]['text']==panels[4]['text']==panels[7]['text']!="":
            return panels[1]['text']
        if panels[2]['text']==panels[5]['text']==panels[8]['text']!="":
            return panels[2]['text']
        if panels[3]['text']==panels[6]['text']==panels[9]['text']!="":
            return panels[3]['text']
        if panels[1]['text']==panels[5]['text']==panels[9]['text']!="":
            return panels[1]['text']
        if panels[3]['text']==panels[5]['text']==panels[7]['text']!="":
            return panels[3]['text']
        return None

    winner = win()
    if winner:
        tkinter.messagebox.showinfo("Result", f"Player {winner} Wins!")
        return

    if count > 8:
        tkinter.messagebox.showinfo("Result", "Match Tied!!")
            

root.mainloop()
