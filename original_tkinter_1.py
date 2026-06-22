import tkinter as tk
from tkinter import messagebox
from decimal import Decimal, ROUND_HALF_UP, InvalidOperation


def money_round(value: Decimal) -> Decimal:
    "Округление до копеек."
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parse_decimal(value: str, field_name: str) -> Decimal:
    "Безопасное преобразование строки в Decimal."
    value = value.strip().replace(",", ".")

    if not value:
        raise ValueError(f"Поле «{field_name}» не должно быть пустым.")

    try:
        number = Decimal(value)
    except InvalidOperation:
        raise ValueError(f"Поле «{field_name}» должно содержать число.")

    return number


def calculate_tips():
    try:
        bill_amount = parse_decimal(entry_bill.get(), "Сумма счёта")
        tip_percent = parse_decimal(entry_tip.get(), "Процент чаевых")

        guests_text = entry_guests.get().strip()

        if not guests_text:
            raise ValueError("Поле «Количество гостей» не должно быть пустым.")

        if not guests_text.isdigit():
            raise ValueError("Количество гостей должно быть целым числом.")

        guests_count = int(guests_text)

        if bill_amount <= 0:
            raise ValueError("Сумма счёта должна быть больше нуля.")

        if tip_percent < 0:
            raise ValueError("Процент чаевых не может быть отрицательным.")

        if guests_count <= 0:
            raise ValueError("Количество гостей должно быть больше нуля.")

        tips = money_round(bill_amount * tip_percent / Decimal("100"))
        total = money_round(bill_amount + tips)
        per_person = money_round(total / Decimal(guests_count))

        result_text.set(
            f"Чаевые: {tips} ₽\n"
            f"Итоговая сумма: {total} ₽\n"
            f"Сумма на человека: {per_person} ₽"
        )

    except ValueError as error:
        messagebox.showerror("Ошибка ввода", str(error))
    except Exception as error:
        messagebox.showerror(
            "Ошибка",
            f"Произошла непредвиденная ошибка:\n{error}"
        )


def clear_fields():
    entry_bill.delete(0, tk.END)
    entry_tip.delete(0, tk.END)
    entry_guests.delete(0, tk.END)
    result_text.set("Результат появится здесь")


# Создание окна
window = tk.Tk()
window.title("Калькулятор чаевых")
window.geometry("420x360")
window.resizable(False, False)

# Заголовок
title_label = tk.Label(
    window,
    text="Калькулятор чаевых",
    font=("Arial", 18, "bold")
)
title_label.pack(pady=15)

# Основной контейнер
frame = tk.Frame(window)
frame.pack(pady=10)

# Поле: сумма счёта
label_bill = tk.Label(frame, text="Сумма счёта, ₽:")
label_bill.grid(row=0, column=0, padx=10, pady=8, sticky="e")

entry_bill = tk.Entry(frame, width=20)
entry_bill.grid(row=0, column=1, padx=10, pady=8)

# Поле: процент чаевых
label_tip = tk.Label(frame, text="Процент чаевых, %:")
label_tip.grid(row=1, column=0, padx=10, pady=8, sticky="e")

entry_tip = tk.Entry(frame, width=20)
entry_tip.grid(row=1, column=1, padx=10, pady=8)

# Поле: количество гостей
label_guests = tk.Label(frame, text="Количество гостей:")
label_guests.grid(row=2, column=0, padx=10, pady=8, sticky="e")

entry_guests = tk.Entry(frame, width=20)
entry_guests.grid(row=2, column=1, padx=10, pady=8)

# Кнопки
button_frame = tk.Frame(window)
button_frame.pack(pady=10)

calculate_button = tk.Button(
    button_frame,
    text="Рассчитать",
    width=15,
    command=calculate_tips
)
calculate_button.grid(row=0, column=0, padx=10)

clear_button = tk.Button(
    button_frame,
    text="Очистить",
    width=15,
    command=clear_fields
)
clear_button.grid(row=0, column=1, padx=10)

# Вывод результата
result_text = tk.StringVar()
result_text.set("Результат появится здесь")

result_label = tk.Label(
    window,
    textvariable=result_text,
    font=("Arial", 13),
    justify="left",
    bg="#f2f2f2",
    width=35,
    height=5,
    relief="groove"
)
result_label.pack(pady=15)

# Запуск приложения
window.mainloop()
