import logging


#1
def square_positiv(x):
    assert x >  0, "x не может быть отрицательным"
    return pow(x,2)

#2
def first_item(items):
    assert len(items) > 0, "Список пустой"
    return items[0]


#3
def greet(name):
    assert isinstance(name,str), "Нужна строка"
    return name

#4
def get_grade(score):
    assert 0 <= score <= 100, "Score может быть только в диапазоне от 0 до 100"
    return score


#5
def add_unique(items, item):
    assert item not in items, "Такой элемент уже есть в списке"
    return items


logger = logging.getLogger(__name__)
logger.setLevel(logging.WARNING)

console_handler = logging.StreamHandler()
console_handler.setLevel(logging.INFO)

file_handler = logging.FileHandler(filename='lesson_16.log', encoding='utf-8')
file_handler.setLevel(logging.ERROR)

console_formatter = logging.Formatter('%(asctime)s -%(name)s - %(levelname)s - %(message)s - %(filename)s - %(lineno)d')
file_formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')

console_handler.setFormatter(console_formatter)
file_handler.setFormatter(file_formatter)

logger.addHandler(console_handler)
logger.addHandler(file_handler)

a = 5
logger.info('test started')
logger.warning('user tried devide by zero')
logger.debug(f'User set a as {a}')
logger.critical('Server not available')













logging.basicConfig(
    level=logging.WARNING,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%d-%m-%y %H:%M:%S'
)

a = 5
logging.info('Test started')
logging.warning("User tried divide by zero")
logging.debug(f"User set a as {a}")
logging.critical("Server not available")


