import tkinter as tk
import pyperclip as pycl
import json
import os
import keyboard



class clipboard_Server():
    def __init__(self, master):
        keyboard.add_hotkey("ctrl+alt+k", lambda: self.master.after(0, self.quit_app))

        # ui setting 
        self.master = master
        self.master.title("clipboard server")
        self.master.geometry("400x270") # default: 400x270
        self.master.columnconfigure(1, weight=1)
        self.c_label = ""

        self.boxes = []
        self.mode = ""


        # ui
        for i in range(5):
            number_label = tk.Label(self.master, text=i+1)
            number_label.grid(row=i, column=0, padx=6, pady=3, sticky="ew")

            box = tk.Entry(self.master)
            box.grid(row=i, column=1, padx=3, pady=3, sticky="ew")
            self.boxes.append(box)

            c_btn = tk.Button(self.master, text="copy", command=lambda i=i: self.copy(i))
            c_btn.grid(row=i, column=2, padx=3, pady=3)

            p_btn = tk.Button(self.master, text="paste", command= lambda i=i: self.paste(i))
            p_btn.grid(row=i, column=3, padx=3, pady=3)

        self.c_label = tk.Label(self.master, text="")
        self.c_label.grid(row=5, column=1, columnspan=1, padx=3, pady=3)

        self.info_label = tk.Label(self.master, text="shift+f1: copy mode / shift+f2: paste mode")
        self.info_label.grid(row=6, column=0, columnspan=3, padx=3, pady=3)

        self.load_data()

        keyboard.add_hotkey("shift+f1", lambda: self.show_popup("copy"))
        keyboard.add_hotkey("shift+f2", lambda: self.show_popup("paste"))

        for i in range(1, 6):
            keyboard.add_hotkey(f"{i}", lambda i=i: self.call_cmd(i))


    # functions
    def copy(self, i):
        data = self.boxes[i].get()
        pycl.copy(data)
        self.c_label.config(text="Copied!")
        self.master.after(2000, lambda: self.c_label.config(text=""))


    def paste(self, i):
        self.boxes[i].delete(0, tk.END)
        self.boxes[i].insert(0, pycl.paste())
        self.c_label.config(text="Pasted!")
        self.master.after(2000, lambda: self.c_label.config(text=""))


    def save_data(self):
        data_dict = {}
        for i in range(5):
            data_dict[str(i)] = self.boxes[i].get()

        data_dict["geometry"] = self.master.geometry()

        with open("data.json", mode="w", encoding="utf-8") as f:
            json.dump(data_dict, f, indent=4, ensure_ascii=False)


    def load_data(self):
        if os.path.exists("data.json"):
            data_dict = {}
            with open("data.json", mode="r", encoding="utf-8") as f:
                data_dict = json.load(f)
            for i in range(5):
                self.boxes[i].insert(0, data_dict[str(i)])
            if "geometry" in data_dict:
                self.master.geometry(data_dict["geometry"])


    def quit_app(self):
        self.save_data()
        self.master.destroy()


    def show_popup(self, mode):
        self.mode = mode
        self.c_label.config(text=f"{self.mode} mode")
        self.info_label.config(text="press 1-5")

        self.master.deiconify()
        self.master.attributes("-topmost", True)
        self.master.focus_force()


    def call_cmd(self, number):
        self.info_label.config(text="shift+f1: copy mode / shift+f2: paste mode")
        if self.mode == "copy":
            self.copy(number-1)
            self.mode = ""
        if self.mode == "paste":
            self.paste(number-1)
            self.mode = ""



# execution
if __name__ == "__main__":
    try:
        from ctypes import windll
        windll.shcore.SetProcessDpiAwareness(1)
    except:
        pass

    win = tk.Tk()
    app = clipboard_Server(win)
    win.protocol("WM_DELETE_WINDOW", app.quit_app)
    win.mainloop()