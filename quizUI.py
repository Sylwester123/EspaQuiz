import tkinter as tk
import random
import bathroom_words

class QuizApp:
    def __init__(self, master):
        self.master = master
        self.score = 0
        self.question_number = 0

        self.word_label = tk.Label(master, text="", font=("Arial", 16))
        self.word_label.pack(pady=20)

        # przyciski odpowiedzi
        self.buttons = []
        for letter in ["A", "B", "C"]:
            btn = tk.Button(master, text="", width=20, command=lambda l=letter: self.check_answer(l))
            btn.pack(pady=5)
            self.buttons.append(btn)

        # przycisk "Następne pytanie"
        self.next_button = tk.Button(master, text="Następne pytanie", command=self.next_question)
        self.next_button.pack(pady=10)
        self.next_button.pack_forget()  # ukrywamy na początku

        self.next_question()

    def next_question(self):
        # ukrywamy przycisk po kliknięciu
        self.next_button.pack_forget()

        self.current_word = random.choice(bathroom_words.WORDS)
        self.correct_word = self.current_word[0]  # hiszpańskie
        self.word_label.config(text=f"Jak jest po hiszpańsku: {self.current_word[1]}?")

        # losujemy inne odpowiedzi
        others = [w[0] for w in bathroom_words.WORDS if w != self.current_word]
        wrong_answers = random.sample(others, 2)

        # łączymy i tasujemy
        self.options = [self.correct_word] + wrong_answers
        random.shuffle(self.options)

        # przypisujemy tekst do przycisków
        for i, btn in enumerate(self.buttons):
            btn.config(text=self.options[i], state=tk.NORMAL)

    def check_answer(self, letter):
        index = ["A", "B", "C"].index(letter)
        chosen_word = self.options[index]

        if chosen_word == self.correct_word:
            self.score += 1
            feedback = f"Za łatwe? Czy oszukujesz? Twój wynik: {self.score}"
        else:
            feedback = f"Ha, mam cię! Źle! Poprawna odpowiedź: {self.correct_word}"

        self.word_label.config(text=feedback)

        # wyłączamy przyciski odpowiedzi, pokazujemy przycisk "Następne"
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)
        self.next_button.pack()

root = tk.Tk()
app = QuizApp(root)
root.mainloop()
