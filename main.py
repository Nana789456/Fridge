from datetime import datetime, date, timedelta
from decimal import Decimal  # из модуля decimal импортируем класс Decimal


DATE_FORMAT = '%Y-%m-%d'


class Fridge:
    def __init__(self, name, capacity, goods):
        self.name = name
        self.capacity = capacity
        self.goods = goods

    def _add_info(
        self, title, amount, expiration_date
    ):  # информация:задаются параметры функции add (словарьсо списком продуктов, название продукта, количество, срок годности)
        good_info = {'amount': amount, 'expiration_date': expiration_date}

        if (
            not title in self.goods
        ):  # проверяем есть продукт по ключу title в словаре items
            self.goods[title] = [
                good_info
            ]  # {'Хлеб': [{'amount': Decimal('1'), 'expiration_date': None}]}, если продукта нет,то сначала добавляем елемент
            # по ключу title в словаре items мы обращаемся к его значению и присваиваем этому значению список с информацией о товаре (инициализация)
        else:
            self.goods[title].append(good_info)  # если уже есть продукт, то добавляем
            # по ключу title в словаре items мы обращаемся к его значению (списку) и добавляем информацию о новой партии товара в данный список


    def _prep_info(self, title, amount, expiration_date):  # #функция принимает параметры (объявление функции)
        if not isinstance(title, str):  # проверка принадлежности названия товара к строчному типу
            title = str(title)  # преобразовываем(приводим к типу str) в тип str (переприсваиваем значение title)
        title = title.lower()

        if not isinstance(amount, Decimal):  # проверка количества товара к числовому типу
            amount = Decimal(str(amount))
        if (expiration_date):  # если expiration_date равно None или пустое значение, то внутрь мы не попадаем
            expiration_date = datetime.strptime(
                expiration_date, DATE_FORMAT
            ).date()  # мы парсим(преобразуем) строку в объект времени datetime
        return (title, amount, expiration_date)  # возврат значений в виде кортежа



    def add(self, title, amount, expiration_date=None, size_good=0):
        # в определении фуекции написаны принимаемые параметры, первые 3 параметра - позиционные параметры(все передается по порядку),
        # 1 параметр по умолчанию, их можно уже передавать не по порядку. Обязательно передавать только позционные параметры

        # Проверки
        if not isinstance(self.goods, dict):
            raise TypeError("goods НЕ словарь")
        
        # Подготовка данных
        title, amount, expiration_date = self._prep_info(title, amount, expiration_date)
        # позиционные аргументы, все эти значения автоматически распаковываются из кортежа и присваивается переменным

        # Добавление продукта в холодильник
        self._add_info(title, amount, expiration_date)


    def add_by_note(self, note):

        # Проверки
        if not isinstance(self.goods, dict):
            raise TypeError("goods НЕ словарь")

        if not isinstance(note, str):
            raise TypeError("note НЕ строка")

        # Подготовка данных
        note_info = note.strip().split(' ')

        try:
            datetime.strptime(note_info[-1], DATE_FORMAT)
            expiration_date = note_info[-1]

        except(Exception):
            expiration_date = None

        if not expiration_date:
            amount = note_info[-1]
            title = ' '.join(note_info[0:-1])

        else:
            amount = note_info[-2]
            title = ' '.join(note_info[0:-2])

        # Подготовка данных
        title, amount, expiration_date = self._prep_info(title, amount, expiration_date)

        # Добавление продукта в холодильник
        self._add_info(title, amount, expiration_date)

    
    def find(self, needle):
        return [good.lower() for good in self.goods if needle.lower() in good.lower()]
        
        
    def amount(self, needle: str) -> Decimal:
        good_names = self.find(needle)

        goods_item_count = Decimal('0')
        for good_name in good_names:
            for good in self.goods[good_name]:
                goods_item_count += Decimal(str(good['amount']))
        return goods_item_count
    

    def expire(self, in_advance_days: int = 0) -> list:

        expire_list = []

        today = date.today()
        expire_date = today + timedelta(days=in_advance_days)

        for good_name in self.goods:
            goods_item_count = Decimal('0')
            for good in self.goods[good_name]:
                if not good['expiration_date']:
                    continue

                if expire_date >= good['expiration_date']:
                    goods_item_count += good['amount']

            if goods_item_count != 0: 
                expire_list.append((good_name, goods_item_count))

        return expire_list
