import lib
import os
from pathlib import Path
from multiprocessing import Process
from multiprocessing.managers import SyncManager
import time
import random

def examiner_worker(examiner, student_queue, exam, start_time):
    lunch_taken = False

    while True:
        if not lunch_taken and (time.time() - start_time) >= 30:
            examiner.set_chill(True)
            time.sleep(random.uniform(12, 18))
            examiner.set_chill(False)
            lunch_taken = True
            
        try:
            student = student_queue.get(timeout=0.5)
        except:
            break
            
        examiner.set_current_student(student.get_name())
        is_passed, exam_time = exam.exam_pipeline(student, examiner)
        # time.sleep(exam_time)
        examiner.set_current_student("-")

def main():
    class ExamManager(SyncManager):
        pass

    ExamManager.register('Student', lib.Student)
    ExamManager.register('Examiner', lib.Examiner)
    ExamManager.register('Exam', lib.Exam)
    ExamManager.register('Question', lib.Question)

    base = Path(__file__).resolve().parent
    with open(base / 'questions.txt', 'r', encoding='utf-8') as f:
        questions = list(map(lambda line: lib.Question(line.strip()), f))
    with open(base / 'students.txt', 'r', encoding='utf-8') as f:    
        students = list(map(lambda line: lib.Student(*map(str, line.strip().split())), f))
    with open(base / 'examiners.txt', 'r', encoding='utf-8') as f:
        examiners = list(map(lambda line: lib.Examiner(*map(str, line.strip().split())), f))

    with ExamManager() as manager:
        student_queue = manager.Queue()
        
        managed_students = manager.list()
        managed_examiners = manager.list()
        managed_questions = manager.list()

        for s in students:
            proxy_student = manager.Student(s.get_name(), s.get_gender())
            student_queue.put(proxy_student)
            managed_students.append(proxy_student)

        for e in examiners:
            proxy_examiner = manager.Examiner(e.get_name(), e.get_gender())
            managed_examiners.append(proxy_examiner)

        for q in questions:
            managed_questions.append(manager.Question(q.get_question()))

        exam = manager.Exam(managed_students, managed_examiners, managed_questions, [])

        processes = []
        start_time = time.time()

        for e in managed_examiners:
            p = Process(target=examiner_worker, 
                       args=(e, student_queue, exam, start_time))
            p.start()
            processes.append(p)

        while any(p.is_alive() for p in processes):
            os.system('cls' if os.name == 'nt' else 'clear')
            lib.Draw.draw_tables(managed_students, managed_examiners, start_time)
            time.sleep(0.5)
        
        for p in processes:
            p.join()

        os.system('cls' if os.name == 'nt' else 'clear')
        lib.Draw.draw_final(managed_students, managed_examiners, managed_questions, start_time)
    
if __name__ == '__main__':
    main()