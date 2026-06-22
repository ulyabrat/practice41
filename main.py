from decimal import Decimal, ROUND_HALF_UP, InvalidOperation

from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput


Window.softinput_mode = "below_target"


def money_round(value: Decimal) -> Decimal:
    """Округление до копеек."""
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parse_decimal(value: str, field_name: str) -> Decimal:
    """Безопасное преобразование строки в Decimal."""
    value = value.strip().replace(",", ".")

    if not value:
        raise ValueError(f"Поле «{field_name}» не должно быть пустым.")

    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError(f"Поле «{field_name}» должно содержать число.") from exc

    return number


class TipCalculatorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=dp(20), spacing=dp(12), **kwargs)

        self.add_widget(
            Label(
                text="Калькулятор чаевых",
                font_size="24sp",
                bold=True,
                size_hint_y=None,
                height=dp(52),
            )
        )

        self.entry_bill = self._add_labeled_input("Сумма счёта, ₽", "Например: 2500")
        self.entry_tip = self._add_labeled_input("Процент чаевых, %", "Например: 10")
        self.entry_guests = self._add_labeled_input("Количество гостей", "Например: 4", input_filter="int")

        buttons = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(10))
        calculate_button = Button(text="Рассчитать", on_press=lambda *_: self.calculate_tips())
        clear_button = Button(text="Очистить", on_press=lambda *_: self.clear_fields())
        buttons.add_widget(calculate_button)
        buttons.add_widget(clear_button)
        self.add_widget(buttons)

        self.result_label = Label(
            text="Результат появится здесь",
            font_size="18sp",
            halign="left",
            valign="middle",
            size_hint_y=None,
            height=dp(110),
        )
        self.result_label.bind(size=self._update_result_text_size)
        self.add_widget(self.result_label)

    def _add_labeled_input(self, label_text: str, hint_text: str, input_filter=None) -> TextInput:
        self.add_widget(Label(text=label_text, font_size="17sp", size_hint_y=None, height=dp(28)))
        input_widget = TextInput(
            hint_text=hint_text,
            multiline=False,
            input_filter=input_filter,
            input_type="number",
            font_size="18sp",
            size_hint_y=None,
            height=dp(48),
            write_tab=False,
        )
        self.add_widget(input_widget)
        return input_widget

    def _update_result_text_size(self, *_):
        self.result_label.text_size = self.result_label.size

    def show_error(self, message: str):
        popup = Popup(
            title="Ошибка ввода",
            content=Label(text=message, halign="center", valign="middle"),
            size_hint=(0.9, None),
            height=dp(220),
        )
        popup.open()

    def calculate_tips(self):
        try:
            bill_amount = parse_decimal(self.entry_bill.text, "Сумма счёта")
            tip_percent = parse_decimal(self.entry_tip.text, "Процент чаевых")

            guests_text = self.entry_guests.text.strip()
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

            self.result_label.text = (
                f"Чаевые: {tips} ₽\n"
                f"Итоговая сумма: {total} ₽\n"
                f"Сумма на человека: {per_person} ₽"
            )
        except ValueError as error:
            self.show_error(str(error))
        except Exception as error:
            self.show_error(f"Произошла непредвиденная ошибка:\n{error}")

    def clear_fields(self):
        self.entry_bill.text = ""
        self.entry_tip.text = ""
        self.entry_guests.text = ""
        self.result_label.text = "Результат появится здесь"


class TipCalculatorApp(App):
    title = "Калькулятор чаевых"

    def build(self):
        return TipCalculatorLayout()


if __name__ == "__main__":
    TipCalculatorApp().run()
