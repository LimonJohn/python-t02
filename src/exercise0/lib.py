import random
import prettytable
import time

class Human:
    def __init__(self, name, gender):
        self._name = name
        self._gender = gender
    # Весь ужас начинается здесь
    def get_name(self): return self._name
    def get_gender(self): return self._gender

class Student(Human):
    def __init__(self, name, gender):
        super().__init__(name, gender)
        self._status = 'Очередь'
        self._speed = None

    def get_status(self): return self._status
    def set_status(self, value): self._status = value

    def get_speed(self): return self._speed
    def set_speed(self, value): self._speed = value


class Examiner(Human):
    def __init__(self, name, gender):
        super().__init__(name, gender)
        self._total_students = 0
        self._failed_students = 0
        self._work_time = 0
        self._current_student = None
        self._chill = False

    def get_total_students(self): return self._total_students
    def set_total_students(self, value): self._total_students = value

    def get_failed_students(self): return self._failed_students
    def set_failed_students(self, value): self._failed_students = value

    def get_work_time(self): return self._work_time
    def set_work_time(self, value): self._work_time = value

    def get_current_student(self): return self._current_student
    def set_current_student(self, value): self._current_student = value

    def get_chill(self): return self._chill
    def set_chill(self, value): self._chill = value

    @staticmethod
    def reroll():
        return random.choice([True, False, False])

class Question:
    def __init__(self, question):
        self._question = question
        self._words = question.split()
        self._correct_answers_count = 0
    
    def __str__(self): return f'{self.get_question()}'

    def get_question(self): return self._question
    def get_words(self): return self._words
    def get_correct_answers_count(self): return self._correct_answers_count
    def set_correct_answers_count(self, value): self._correct_answers_count = value

    @staticmethod
    def golden_ratio(n):
        phi = 1.618
        probabilities = []
        remaining = 1.0
        for i in range(n - 1):
            prob = remaining / phi
            probabilities.append(prob)
            remaining -= prob
        probabilities.append(remaining)
        return probabilities

    def word_probability(self, gender):
        words = self.get_words()  # получаем список слов через геттер
        probabilities = self.golden_ratio(len(words))
        if gender == 'Ж':
            probabilities.reverse()
        return random.choices(words, weights=probabilities, k=1)

class Exam:
    def __init__(self, students, examiners, questions, student_queue):
        self.students = students
        self.examiners = examiners
        self.questions = list(questions)
        self.start_time = time.time()
        self.student_queue = list(students)

    def exam_pipeline(self, student, examiner):
        # Студенту задается 3 случайных вопроса из банка
        assigned_questions = random.sample(self.questions, 3)
        
        correct_count = 0
        incorrect_count = 0
        
        for question in assigned_questions:
            correct_answers = set()
            # Экзаменатор выбирает первое верное слово
            first_word = question.word_probability(examiner.get_gender())[0]
            correct_answers.add(first_word)
            
            # С вероятностью 1/3 экзаменатор выбирает дополнительные слова
            while Examiner.reroll() and len(correct_answers) < len(question.get_words()):
                next_word = question.word_probability(examiner.get_gender())[0]
                correct_answers.add(next_word)
                
            # Студент отвечает
            student_answer = question.word_probability(student.get_gender())[0]
            
            # Проверка ответа
            if student_answer in correct_answers:
                correct_count += 1
                question.set_correct_answers_count(question.get_correct_answers_count() + 1)
            else:
                incorrect_count += 1

        # Вносим фактор настроения препода
        current_mood = random.choices(["Bad", "Neutral", "Good"], 
                                      weights=[1/8, 5/8, 1/4], k=1)[0]
        
        if current_mood == "Good":
            is_passed = True
        elif current_mood == "Bad":
            is_passed = False
        else:
            is_passed = correct_count > incorrect_count

        # Расчет затраченного времени (длина имени экзаменатора +- 1 секунда)
        name_length = len(examiner.get_name())
        exam_time = random.uniform(name_length - 1, name_length + 1)
        time.sleep(exam_time)
        # Обновление статусов
        student.set_status("Сдал" if is_passed else "Провалил")
        student.set_speed(exam_time)

        examiner.set_total_students(examiner.get_total_students() + 1)
        examiner.set_work_time(examiner.get_work_time() + exam_time)

        if not is_passed:
            examiner.set_failed_students(examiner.get_failed_students() + 1)
        return is_passed, exam_time

class Draw:
    @staticmethod
    def draw_tables(students, examiners, start_time):
        table_student = prettytable.PrettyTable()
        table_examiner = prettytable.PrettyTable()

        table_student.field_names = ["Студент", "Статус"]
        table_examiner.field_names = [
            "Экзаменатор", "Текущий студент", "Всего студентов", 
            "Завалил", "Время работы"
        ]

        sort_order = {"Очередь": 0, "Сдал": 1, "Провалил": 2}
        sorted_students = sorted(students, key=lambda s: sort_order.get(s.get_status(), 3))
        
        for s in sorted_students:
            table_student.add_row([s.get_name(), s.get_status()])

        for e in examiners:
            current = e.get_current_student() if e.get_current_student() and not e.get_chill() else "-"
            table_examiner.add_row([
                e.get_name(),
                current,
                e.get_total_students(),
                e.get_failed_students(),
                f"{e.get_work_time():.2f}"
        ])

        print(table_student)
        print("\n")
        print(table_examiner)

        queue_count = sum(1 for s in students if s.get_status() == "Очередь")
        total_students = len(students)
        print(f"\nОсталось в очереди: {queue_count} из {total_students}")
        
        current_time = time.time() - start_time
        print(f"Время с момента начала экзамена: {current_time:.2f}")

    @staticmethod
    def draw_final(students, examiners, questions, start_time):
        table_student = prettytable.PrettyTable()
        table_examiner = prettytable.PrettyTable()

        table_student.field_names = ["Студент", "Статус"]
        table_examiner.field_names = ["Экзаменатор", "Всего студентов", "Завалил", "Время работы"]

        sort_order = {"Сдал": 0, "Провалил": 1}
        sorted_students = sorted(students, key=lambda s: sort_order.get(s.get_status(), 2))
        
        for s in sorted_students:
            table_student.add_row([s.get_name(), s.get_status()])

        for e in examiners:
            current = e.get_current_student() if e.get_current_student() and not e.get_chill() else "-"
            table_examiner.add_row([
                e.get_name(),
                e.get_total_students(),
                e.get_failed_students(),
                f"{e.get_work_time():.2f}"
        ])

        print(table_student)
        print("\n")
        print(table_examiner)

        total_time = time.time() - start_time
        print(f"\nВремя с момента начала экзамена и до момента его завершения: {total_time:.2f}")

        # Лучшие студенты (сдали быстрее всех)
        passed_students = [s for s in students if s.get_status() == "Сдал" and s.get_speed() is not None]
        if passed_students:
            min_time = min(s.get_speed() for s in passed_students)
            best_students = [s.get_name() for s in passed_students if s.get_speed() == min_time]
            print(f"Имена лучших студентов: {', '.join(best_students)}")

        # Лучшие экзаменаторы (наименьший % завалов)
        if examiners:
            def fail_percent(ex):
                return ex.get_failed_students() / ex.get_total_students() if ex.get_total_students() > 0 else 0
            
            min_fail_percent = min(fail_percent(e) for e in examiners)
            best_examiners = [e.get_name() for e in examiners if fail_percent(e) == min_fail_percent]
            print(f"Имена лучших экзаменаторов: {', '.join(best_examiners)}")

        # На отчисление (провалили быстрее всех)
        failed_students = [s for s in students if s.get_status() == "Провалил" and s.get_speed() is not None]
        if failed_students:
            min_fail_speed = min(s.get_speed() for s in failed_students)
            expelled = [s.get_name() for s in failed_students if s.get_speed() == min_fail_speed]
            print(f"Имена студентов, которых после экзамена отчислят: {', '.join(expelled)}")

        # Лучшие вопросы
        if questions:
            max_correct = max(q.get_correct_answers_count() for q in questions)
            best_questions = [q.get_question() for q in questions if q.get_correct_answers_count() == max_correct and max_correct > 0]
            if best_questions:
                print(f"Лучшие вопросы: {', '.join(best_questions)}")
            else:
                print("Лучшие вопросы: Нет верных ответов")

        # Итог экзамена (>85% сдали)
        if len(students) > 0 and (len(passed_students) / len(students)) > 0.85:
            print("Вывод: экзамен удался")
        else:
            print("Вывод: экзамен не удался")
