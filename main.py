import random
import bathroom_words

def choose_word(words):
    return random.choice(words)

word = choose_word(bathroom_words.WORDS)

def display_question(word_in_question, correct_word, all_words):
    others = [w for w in all_words if w != correct_word]
    wrong_answers = random.sample(others, 2)
    
    # wszystkie opcje w jednej liście
    options = [correct_word] + wrong_answers
    random.shuffle(options)  # tasujemy, żeby poprawna nie była zawsze pierwsza
    
    # wyświetlamy pytanie
    print(f"Jak jest po hiszpańsku: {word_in_question}?")
    print(f"A: {options[0]}")
    print(f"B: {options[1]}")
    print(f"C: {options[2]}")
    return options

def check_answer(user_choice, mapping, correct_answer):
    return mapping.get(user_choice) == correct_answer
          

def main():
    score = 0
    for i in range(10):
        # losujemy jedno słowo
        word = choose_word(bathroom_words.WORDS)
        word_in_question = word[1]    # polskie
        correct_word = word[0]        # hiszpańskie

        # generujemy opcje
        options = display_question(word_in_question, correct_word, [w[0] for w in bathroom_words.WORDS])

        # mapowanie do liter A,B,C
        mapping = {'A': options[0], 'B': options[1], 'C': options[2]}
        
        # wymuszamy tylko A, B lub C
        while True:
            user_choice = input("Wybierz A, B lub C: ").upper()
            if user_choice in ['A', 'B', 'C']:
                break
            else:
                print("Niepoprawny wybór! Wpisz tylko A, B lub C.")

        if check_answer(user_choice, mapping, correct_word):
            score += 1
            print(f"Poprawnie! Twój wynik: {score}")
        else:
            print(f"Ha! Źle! Poprawna odpowiedź: {correct_word}. Twój wynik: {score}")

    print(f"Koniec quizu! Twój wynik: {score}/10")


if __name__ == "__main__":
    main()