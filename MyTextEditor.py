from tkinter import *
from tkinter.filedialog import askopenfile, asksaveasfile

window = Tk()
window.title("Editor")
window.geometry('500x400')

def open_file():
    file1 = askopenfile(mode='r', filetypes=[("textfiles", "*.txt"), ("All files", "*.*")])
    if file1 is not None:
        content = file1.read()
        text1.delete("0.0", END)
        text1.insert("0.0", content)
    file1.close()

def save_file():
    file1 = asksaveasfile(mode='w', filetypes=[("textfiles", "*.txt"), ("All files", "*.*")])
    if file1 is not None:
        content = text1.get("1.0", END)
        file1.write(content)
    file1.close()

button1 = Button(text="open", width=10, command=open_file)
button1.grid(row=1, column=1, padx=10)
button1 = Button(text="Save", width=10, command=save_file)
button1.grid(row=2, column=1)
text1 = Text(bg='lightblue', width=45, height=20)
text1.grid(row=1, column=2, rowspan=2, padx=20, pady=20)
window.mainloop()