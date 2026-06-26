"""
Мы будем использовать этот скрипт для обучения Python абсолютных новичков
Этот скрипт — пример реализации Fizz-Buzz на Python

Задача FizzBuzz:
Для всех целых чисел от 1 до 99 включительно:
    # выводить fizz для чисел, кратных 3
    # выводить buzz для чисел, кратных 5
    # выводить fizzbuzz для чисел, кратных и 3, и 5
"""
import conf

def fizzbuzz(max_num):
    "Этот метод реализует FizzBuzz"
    
    # намеренно добавляем несколько избыточных объявлений
    # мы сделаем наш скрипт "компактнее" в одном из следующих упражнений
    three_mul = 'fizz'
    five_mul = 'buzz'
    num1 = conf.num1
    num2 = conf.num2  # Исправлено: заменено conf.num на conf.num2
    
    # Погуглите 'range в python', чтобы узнать, что он делает
    for i in range(1, max_num):
        # % или деление по модулю возвращает остаток от деления
        if i % num1 == 0 and i % num2 == 0:
            print(i, three_mul + five_mul)
        elif i % num1 == 0:
            print(i, three_mul)
        elif i % num2 == 0:
            print(i, five_mul)

#----НАЧАЛО СКРИПТА
if __name__ == '__main__':
    fizzbuzz(100)
