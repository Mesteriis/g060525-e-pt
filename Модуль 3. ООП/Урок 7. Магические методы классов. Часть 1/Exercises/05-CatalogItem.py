# Задача (повышенной сложности): Класс CatalogItem — стабильная идентичность при изменяемых данных
#
# Описание:
# Реализуйте хешируемый класс для элемента каталога товаров, у которого:
# - Есть неизменяемая идентичность (SKU + locale), определяющая "кто это".
# - Есть изменяемые произвольные атрибуты (attrs), которые описывают текущее состояние
#   и НЕ участвуют в сравнении/хешировании.
#
# Требования:
# 1) Идентичность:
#    - Приватные атрибуты __sku: str и __locale: str.
#    - Идентичность определяется ТОЛЬКО парой (sku, locale).
#    - Эти поля задаются в конструкторе и после этого не изменяются
#      (read-only свойства без сеттеров).
#    - locale должен содержать символ '_' и непустые части до/после него.
#
# 2) Изменяемые данные:
#    - Приватный атрибут __attrs: dict[str, Any].
#    - Методы:
#       set_attr(key, value) — установить/обновить атрибут.
#       get_attr(key, default=None) — получить атрибут или default.
#       del_attr(key) — удалить атрибут, вернуть True/False в зависимости от успеха.
#       attrs_copy() — вернуть глубокую копию словаря атрибутов.
#
# 3) Сравнение и хеш:
#    - __eq__ — True, если тип объектов совпадает и (sku, locale) равны.
#    - __hash__ — строится только из (sku, locale).
#    - Изменение attrs не должно влиять на равенство и хеш.
#
# 4) Представление:
#    - __repr__ — подробный вид: CatalogItem(sku='...', locale='...', attrs={...})
#    - __str__ — краткий вид: "[SKU|LOCALE] attrs=N" (N — количество атрибутов).
#
# 5) Удобный метод:
#    - copy_with(**new_attrs) — возвращает НОВЫЙ объект с той же идентичностью,
#      но с атрибутами = (текущие + new_attrs).
#
# 6) Демонстрация (в main()):
#    - Два объекта с одинаковыми sku/locale, но разными attrs → равны, hash равен.
#    - Добавить в set, изменить attrs → поиск по set не ломается.
#    - Использовать как ключ dict, изменить attrs → доступ по ключу работает.
#    - Сравнение с подклассом даёт False.
#    - copy_with(...) создаёт новый объект с той же идентичностью.


from copy import deepcopy
# Что значит "глубокая копия"?
# - `copy.copy()` делает поверхностную копию:
#     - сам словарь копируется, но вложенные объекты (списки, словари, другие контейнеры)
#       остаются ССЫЛКАМИ на те же самые объекты в оригинале.
#     - изменение вложенного объекта в копии отразится на оригинале.
#
# - `copy.deepcopy()` делает полную рекурсивную копию:
#     - копируется сам словарь и все вложенные в него объекты, включая вложенные списки, словари и т.д.
#     - изменения в копии НЕ затрагивают оригинал даже во вложенных структурах.



class CatalogItem:
    """
    Хешируемый элемент каталога с неизменяемой идентичностью (sku + locale)
    и изменяемыми атрибутами (attrs), которые НЕ влияют на __eq__/__hash__.

    Упрощённая версия:
    - Без __slots__ и без магии в __setattr__.
    - «Read-only» обеспечивается отсутствием сеттеров у свойств sku/locale и приватными атрибутами.
    """

    def __init__(self, sku, locale, attrs=None):
        pass

    @property
    def sku(self):
        pass

    @property
    def locale(self):
        pass

    def set_attr(self, key, value):
        pass

    def get_attr(self, key, default=None):
        pass

    def del_attr(self, key):
        pass

    def attrs_copy(self):
        pass

    def __eq__(self, other):
        pass

    def __hash__(self):
        pass

    def __repr__(self):
        pass

    def __str__(self):
        pass

    def copy_with(self, **new_attrs):
        pass

    @staticmethod
    def _valid_locale(value):
        pass


class SubCatalogItem(CatalogItem):
    """Подкласс для проверки «строгого» равенства по типу."""
    pass


def main():
        a = CatalogItem("SKU123", "RU_ru", attrs={"price": 100.0, "tags": ["sale"]})
        b = CatalogItem("SKU123", "RU_ru", attrs={"price": 120.0, "color": "red"})
        c = CatalogItem("SKU123", "EN_us", attrs={"price": 100.0})

        print(a)
        print(repr(a))

        print("a == b:", a == b)
        print("hash(a) == hash(b):", hash(a) == hash(b))
        print("a == c:", a == c)

        s = {a, b, c}
        print("set:", s)

        d = {a: "in stock"}
        print("dict by b:", d[b])

        b.set_attr("price", 999.0)
        print("b attrs:", b.attrs_copy())
        print("dict by a:", d[a])

        sub = SubCatalogItem("SKU123", "RU_ru", attrs={"x": 1})
        print("a == sub:", a == sub)

        a2 = a.copy_with(price=150.0, tags=["new"])
        print("a2:", a2)
        print("a2 attrs:", a2.attrs_copy())
        print("a attrs (unchanged):", a.attrs_copy())


if __name__ == "__main__":
    main()
