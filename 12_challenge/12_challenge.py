"""
Мы будем использовать этот скрипт для обучения Python абсолютных новичков
Этот скрипт — пример реализации Fizz-Buzz на Python

Задача FizzBuzz:
Для всех целых чисел от 1 до 99 включительно:
    # выводить fizz для чисел, кратных 3
    # выводить buzz для чисел, кратных 5
    # выводить fizzbuzz для чисел, кратных и 3, и 5
"""
class FizzBuzz():

    def __init__(self):
        "Конструктор класса"
        # намеренно добавляем несколько избыточных объявлений
        # мы сделаем наш скрипт "компактнее" в одном из следующих упражнений
        self.num1 = 3
        self.num2 = 5  # Исправлено: заменено значение 4 на 5
        self.three_mul = 'fizz'
        self.five_mul = 'buzz'

    def fizzbuzz(self, max_num):
        "Этот метод реализует FizzBuzz"

        # Погуглите 'range в python', чтобы узнать, что он делает
        for i in range(1, max_num):
            # % или деление по модулю возвращает остаток от деления
            if i % self.num1 == 0 and i % self.num2 == 0:
                print(i, self.three_mul + self.five_mul)
            elif i % self.num1 == 0:
                print(i, self.three_mul)
            elif i % self.num2 == 0:
                print(i, self.five_mul)

#----НАЧАЛО СКРИПТА
if __name__ == '__main__':
    # Тестирование класса fizzbuzz
    test_obj = FizzBuzz()
    test_obj.fizzbuzz(100)
