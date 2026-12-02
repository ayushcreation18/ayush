from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput


class CalculatorLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=10, spacing=10, **kwargs)

        self.display = TextInput(
            text="",
            multiline=False,
            readonly=True,
            font_size=36,
            size_hint_y=0.25,
            halign="right",
        )
        self.add_widget(self.display)

        buttons = [
            ["C", "DEL", "/", "*"],
            ["7", "8", "9", "-"],
            ["4", "5", "6", "+"],
            ["1", "2", "3", "="],
            ["0", ".", "", ""],
        ]

        grid = GridLayout(cols=4, spacing=8, size_hint_y=0.75)
        for row in buttons:
            for label in row:
                if not label:
                    grid.add_widget(Button(opacity=0, disabled=True))
                    continue
                btn = Button(text=label, font_size=24)
                btn.bind(on_press=self.on_button_press)
                grid.add_widget(btn)

        self.add_widget(grid)

    def on_button_press(self, instance):
        text = instance.text
        current = self.display.text

        if text == "C":
            self.display.text = ""
        elif text == "DEL":
            self.display.text = current[:-1]
        elif text == "=":
            try:
                allowed = set("0123456789+-*/.() ")
                if current and set(current).issubset(allowed):
                    self.display.text = str(eval(current, {"__builtins__": None}, {}))
                else:
                    self.display.text = "Error"
            except Exception:
                self.display.text = "Error"
        else:
            self.display.text = current + text


class CalcApp(App):
    def build(self):
        return CalculatorLayout()


if __name__ == "__main__":
    CalcApp().run()
