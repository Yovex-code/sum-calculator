import tkinter as tk
from tkinter import messagebox, simpledialog
import json
import os

SAVE_FILE = "data.json"


total = 0
history = []


def save_data():
    data = {
        "history": history,
        "total": total
    }
    with open(SAVE_FILE, "w") as f:
        json.dump(data, f)


def load_data():
    global history, total
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            data = json.load(f)
            history = data.get("history", [])
            total = data.get("total", 0)


def update_total_label():
    total_label.config(text=f"مجموع: {total}")


def refresh_history_list():
    history_list.delete(0, tk.END)
    for item in history:
        history_list.insert(tk.END, item)


def add_number():
    global total
    try:
        num = float(entry.get())
        history.append(num)
        total += num
        update_total_label()
        refresh_history_list()
        save_data()
        entry.delete(0, tk.END)
    except ValueError:
        messagebox.showerror("خطا", "لطفا یک عدد وارد کنید")


def edit_selected():
    global total
    try:
        index = history_list.curselection()[0]
        old_value = history[index]

        new_value = simpledialog.askfloat("ویرایش مقدار", "مقدار جدید را وارد کنید:", initialvalue=old_value)
        if new_value is None:
            return

        # مجموع را اصلاح می‌کنیم
        total -= old_value
        total += new_value

        # آپدیت مقدار در هیستوری
        history[index] = new_value

        update_total_label()
        refresh_history_list()
        save_data()

    except IndexError:
        messagebox.showerror("خطا", "لطفا یک مقدار را از هیستوری انتخاب کنید")


def delete_selected():
    global total
    try:
        index = history_list.curselection()[0]
        value = history.pop(index)
        total -= value

        update_total_label()
        refresh_history_list()
        save_data()

    except IndexError:
        messagebox.showerror("خطا", "لطفا یک مقدار را از هیستوری انتخاب کنید")


def reset_total():
    global total, history
    if messagebox.askyesno("ریست", "آیا برای شیفت بعد ریست شود؟"):
        total = 0
        history = []
        update_total_label()
        refresh_history_list()
        save_data()


# رابط گرافیکی
app = tk.Tk()
app.title("جمع‌کننده اعداد روزانه")
app.geometry("400x507")

title = tk.Label(app, text="ماشین حساب جمع روزانه", font=("Tahoma", 14))
title.pack(pady=10)

entry = tk.Entry(app, font=("Tahoma", 12), justify="center")
entry.pack(pady=5)
entry.bind("<Return>", lambda event: add_number())


add_btn = tk.Button(app, text="اضافه کن", command=add_number, width=15)
add_btn.pack(pady=5)

total_label = tk.Label(app, text="مجموع: 0", font=("Tahoma", 12))
total_label.pack(pady=10)

# لیست هیستوری
history_label = tk.Label(app, text="تاریخچه جمع روزانه:", font=("Tahoma", 12))
history_label.pack(pady=5)

history_list = tk.Listbox(app, font=("Tahoma", 11), height=10)
history_list.pack(pady=5)

# دکمه‌های اصلاح هیستوری
edit_btn = tk.Button(app, text="ویرایش مقدار انتخاب‌شده", command=edit_selected, width=25)
edit_btn.pack(pady=2)

delete_btn = tk.Button(app, text="حذف مقدار انتخاب‌شده", command=delete_selected, width=25)
delete_btn.pack(pady=2)

reset_btn = tk.Button(app, text="ریست برای شیفت بعد", command=reset_total, width=20)
reset_btn.pack(pady=10)


load_data()
update_total_label()
refresh_history_list()

app.mainloop()

#Created by Alireza Yovex