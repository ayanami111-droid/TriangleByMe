import tkinter as tk
from tkinter import messagebox


def check_triangle():
    a = entry_a.get()
    b = entry_b.get()
    c = entry_c.get()

    try:
        a = int(a)
        b = int(b)
        c = int(c)
    except ValueError:
        messagebox.showerror("Ошибка", "Введите целые числа!")
        return

    if a <= 0 or b <= 0 or c <= 0:
        messagebox.showerror("Ошибка", "Числа должны быть положительными!")
        return

    if a + b <= c or a + c <= b or b + c <= a:
        messagebox.showerror("Ошибка", "Треугольник не существует!")
        return

    if a == b == c:
        result = "Равносторонний треугольник"
        color = "green"
    elif a == b or a == c or b == c:
        result = "Равнобедренный треугольник"
        color = "blue"
    else:
        result = "Разносторонний треугольник"
        color = "purple"

    result_label.config(text=result, fg=color)


def clear_fields():
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    entry_c.delete(0, tk.END)
    result_label.config(text="")


root = tk.Tk()
root.title("Определитель треугольника")
root.geometry("400x320")
root.resizable(False, False)

tk.Label(root, text="ОПРЕДЕЛИТЕЛЬ ТРЕУГОЛЬНИКА", font=("Arial", 14, "bold")).pack(pady=10)

frame = tk.Frame(root)
frame.pack(pady=20)

tk.Label(frame, text="Сторона A:").grid(row=0, column=0, padx=5, pady=5)
entry_a = tk.Entry(frame, width=15)
entry_a.grid(row=0, column=1, padx=5, pady=5)

tk.Label(frame, text="Сторона B:").grid(row=1, column=0, padx=5, pady=5)
entry_b = tk.Entry(frame, width=15)
entry_b.grid(row=1, column=1, padx=5, pady=5)

tk.Label(frame, text="Сторона C:").grid(row=2, column=0, padx=5, pady=5)
entry_c = tk.Entry(frame, width=15)
entry_c.grid(row=2, column=1, padx=5, pady=5)

btn_frame = tk.Frame(root)
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Определить тип", command=check_triangle, width=12).pack(side=tk.LEFT, padx=5)
tk.Button(btn_frame, text="Очистить", command=clear_fields, width=8).pack(side=tk.LEFT, padx=5)

tk.Label(root, text="Результат:").pack()
result_label = tk.Label(root, text="", font=("Arial", 12), width=25, height=2, relief="solid")
result_label.pack(pady=10)

root.mainloop()