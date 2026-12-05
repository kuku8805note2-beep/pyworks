import tkinter as tk
from tkinter import messagebox

COMPUTER_TERMS = {
    "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
    "cpu": "컴퓨터의 중앙처리장치",
    "함수": "특정 작업을 수행하는 코드",
    "ram": "주기억 메모리",
}


class ComputerDictionaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("컴퓨터 용어사전")
        self.root.geometry("520x360")
        self.root.resizable(False, False)

        title_label = tk.Label(
            self.root,
            text="컴퓨터 용어사전",
            font=("맑은 고딕", 16, "bold"),
        )
        title_label.pack(pady=(20, 12))

        search_frame = tk.Frame(self.root)
        search_frame.pack(pady=8)

        tk.Label(search_frame, text="검색어:", font=("맑은 고딕", 10)).pack(
            side=tk.LEFT,
            padx=(0, 8),
        )

        self.search_entry = tk.Entry(search_frame, width=28, font=("맑은 고딕", 11))
        self.search_entry.pack(side=tk.LEFT)
        self.search_entry.bind("<Return>", lambda event: self.search_term())

        search_button = tk.Button(
            search_frame,
            text="검색",
            width=8,
            command=self.search_term,
        )
        search_button.pack(side=tk.LEFT, padx=(8, 0))

        self.result_text = tk.Text(
            self.root,
            width=58,
            height=8,
            font=("맑은 고딕", 11),
            wrap=tk.WORD,
            state=tk.NORMAL,
        )
        self.result_text.pack(padx=20, pady=12)

        clear_button = tk.Button(
            self.root,
            text="지우기",
            width=10,
            command=self.clear,
        )
        clear_button.pack(pady=(0, 10))

        self.search_entry.focus_set()

    def search_term(self):
        word = self.search_entry.get().strip()

        if not word:
            messagebox.showwarning("입력 필요", "검색할 용어를 입력하세요.")
            return

        normalized_word = word.casefold()

        for term, definition in COMPUTER_TERMS.items():
            if term.casefold() == normalized_word:
                self.show_result(f"{term}: {definition}")
                return

        self.show_result(f"'{word}'에 대한 설명을 찾을 수 없습니다.")

    def show_result(self, result):
        self.result_text.delete("1.0", tk.END)
        self.result_text.insert(tk.END, result)

    def clear(self):
        self.search_entry.delete(0, tk.END)
        self.result_text.delete("1.0", tk.END)
        self.search_entry.focus_set()


if __name__ == "__main__":
    root = tk.Tk()
    app = ComputerDictionaryApp(root)
    root.mainloop()
