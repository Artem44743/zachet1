"""
Мы будем использовать этот скрипт для обучения Python абсолютных новичков
Этот скрипт — пример чтения чисел из файла на Python

Задача:
Для всех целых чисел от 1 до 99 включительно:
    # Считать входные данные 3, 5 и 100 из входного файла
    # выводить fizz для чисел, кратных 3
    # выводить buzz для чисел, кратных 5
    # выводить fizzbuzz для чисел, кратных и 3, и 5
"""

def fizzbuzz(max_num):
    "Этот метод реализует FizzBuzz"
    
    # намеренно добавляем несколько избыточных объявлений
    # мы сделаем наш скрипт "компактнее" в одном из следующих упражнений
    three_mul = 'fizz'
    five_mul = 'buzz'
    
    # Исправлено: имя файла изменено с 'mifile.txt' на 'myfile.txt'
    # Также синтаксис print изменен под Python 3
    with open('myfile.txt', 'r') as f:
        print('Файл успешно открыт')
        num1 = int(f.readline())   
        num2 = int(f.readline())        
        max_num = int(f.readline())
         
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
