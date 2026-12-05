import tkinter as tk
from tkinter import ttk, messagebox

CATEGORY_UNITS = {
    "길이": ["밀리미터", "센티미터", "미터", "킬로미터", "인치", "피트"],
    "무게": ["밀리그램", "그램", "킬로그램", "톤", "파운드"],
    "온도": ["섭씨", "화씨", "켈빈"],
}

LENGTH_TO_METER = {
    "밀리미터": 0.001,
    "센티미터": 0.01,
    "미터": 1,
    "킬로미터": 1000,
    "인치": 0.0254,
    "피트": 0.3048,
}

WEIGHT_TO_KILOGRAM = {
    "밀리그램": 0.000001,
    "그램": 0.001,
    "킬로그램": 1,
    "톤": 1000,
    "파운드": 0.45359237,
}


class UnitConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("단위변환기")
        self.root.geometry("520x430")
        self.root.resizable(False, False)

        tk.Label(
            root,
            text="단위변환기",
            font=("맑은 고딕", 18, "bold"),
        ).pack(pady=(24, 18))

        category_frame = tk.Frame(root)
        category_frame.pack(pady=8)

        tk.Label(category_frame, text="변환 종류", font=("맑은 고딕", 10)).grid(
            row=0, column=0, padx=8
        )

        self.category_var = tk.StringVar(value="길이")
        self.category_combo = ttk.Combobox(
            category_frame,
            textvariable=self.category_var,
            values=list(CATEGORY_UNITS),
            state="readonly",
            width=12,
            font=("맑은 고딕", 10),
        )
        self.category_combo.grid(row=0, column=1)
        self.category_combo.bind(
            "<<ComboboxSelected>>", lambda event: self.update_units()
        )

        input_frame = tk.Frame(root)
        input_frame.pack(pady=16)

        tk.Label(input_frame, text="변환할 값", font=("맑은 고딕", 10)).grid(
            row=0, column=0, padx=8
        )

        self.value_entry = tk.Entry(input_frame, width=20, font=("맑은 고딕", 11))
        self.value_entry.grid(row=0, column=1, padx=8)
        self.value_entry.bind("<Return>", lambda event: self.convert())

        unit_frame = tk.Frame(root)
        unit_frame.pack(pady=8)

        tk.Label(unit_frame, text="변환 전", font=("맑은 고딕", 10)).grid(
            row=0, column=0, padx=8
        )
        tk.Label(unit_frame, text="변환 후", font=("맑은 고딕", 10)).grid(
            row=0, column=2, padx=8
        )

        self.from_var = tk.StringVar()
        self.to_var = tk.StringVar()

        self.from_combo = ttk.Combobox(
            unit_frame,
            textvariable=self.from_var,
            state="readonly",
            width=12,
            font=("맑은 고딕", 10),
        )
        self.from_combo.grid(row=0, column=1, padx=8)

        tk.Button(
            unit_frame,
            text="⇅",
            width=3,
            command=self.swap_units,
        ).grid(row=0, column=3, padx=8)

        self.to_combo = ttk.Combobox(
            unit_frame,
            textvariable=self.to_var,
            state="readonly",
            width=12,
            font=("맑은 고딕", 10),
        )
        self.to_combo.grid(row=0, column=4, padx=8)

        tk.Button(
            root,
            text="변환하기",
            width=14,
            height=2,
            command=self.convert,
        ).pack(pady=(18, 12))

        self.result_label = tk.Label(
            root,
            text="결과가 여기에 표시됩니다.",
            font=("맑은 고딕", 13),
            wraplength=480,
        )
        self.result_label.pack(pady=12)

        self.update_units()
        self.value_entry.focus_set()

    def update_units(self):
        units = CATEGORY_UNITS[self.category_var.get()]
        self.from_combo.configure(values=units)
        self.to_combo.configure(values=units)
        self.from_var.set(units[0])
        self.to_var.set(units[1] if len(units) > 1 else units[0])
        self.result_label.config(text="결과가 여기에 표시됩니다.")

    def swap_units(self):
        from_unit = self.from_var.get()
        to_unit = self.to_var.get()
        self.from_var.set(to_unit)
        self.to_var.set(from_unit)

    def convert(self):
        value_text = self.value_entry.get().strip()

        if not value_text:
            messagebox.showwarning("입력 필요", "변환할 값을 입력하세요.")
            return

        try:
            value = float(value_text)
        except ValueError:
            messagebox.showerror("잘못된 입력", "숫자만 입력하세요.")
            return

        category = self.category_var.get()
        from_unit = self.from_var.get()
        to_unit = self.to_var.get()

        if category == "길이":
            result = value * LENGTH_TO_METER[from_unit] / LENGTH_TO_METER[to_unit]
        elif category == "무게":
            result = value * WEIGHT_TO_KILOGRAM[from_unit] / WEIGHT_TO_KILOGRAM[to_unit]
        else:
            result = self.convert_temperature(value, from_unit, to_unit)

        self.result_label.config(
            text=f"{value:g} {from_unit} = {result:.10g} {to_unit}"
        )

    def convert_temperature(self, value, from_unit, to_unit):
        if from_unit == "섭씨":
            celsius = value
        elif from_unit == "화씨":
            celsius = (value - 32) * 5 / 9
        else:
            celsius = value - 273.15

        if to_unit == "섭씨":
            return celsius
        if to_unit == "화씨":
            return celsius * 9 / 5 + 32
        return celsius + 273.15


if __name__ == "__main__":
    root = tk.Tk()
    app = UnitConverterApp(root)
    root.mainloop()
