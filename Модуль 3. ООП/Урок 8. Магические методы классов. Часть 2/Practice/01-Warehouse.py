# Класс Warehouse — карта склада
# Реализовать хранение количества товаров по их коду (SKU).
# Методы:
#   __setitem__(sku, qty) — установка количества товара (qty ≥ 0).
#       Если qty = 0 → товар автоматически удаляется.
#   __getitem__(sku) — получение текущего количества.
#       Если товара нет → вернуть 0.
#   __delitem__(sku) — полное удаление позиции.
#       При удалении выводить сообщение "Товар {sku} удалён".
#
# Идея: имитируем реальный склад, где при установке количества
# 0 товар автоматически списывается, а отсутствие позиции
# не приводит к ошибке.

class Warehouse:
    def __init__(self):
        # словарь для хранения товаров: {sku: qty}
        self._items = {}

    def __setitem__(self, sku, qty):
        if qty < 0:
            raise ValueError('Количество не может быть отрицательным')
        if qty == 0:
            # del self._items[sku]
            self._items.pop(sku, None)
        else:
            self._items[sku] = qty

    def __getitem__(self, sku):
        return self._items.get(sku, 0)

    def __delitem__(self, sku):
        if sku in self._items:
            del self._items[sku]
            print(f'Товар {sku} удалён')
        else:
            print(f'Товар {sku} отсутствует на складе')


# ===== Пример использования =====
warehouse = Warehouse()

# Добавление товара
warehouse["A101"] = 50
warehouse["B202"] = 15
print(warehouse["A101"])  # 50

# Обновление количества
warehouse["A101"] = 30
print(warehouse["A101"])  # 30

# Автоматическое удаление при qty = 0
warehouse["B202"] = 0
print(warehouse["B202"])  # 0

# Удаление с сообщением
del warehouse["A101"]  # Товар A101 удалён
print(warehouse["A101"])  # 0

# Удаление несуществующего товара
del warehouse["C303"]  # Товар C303 отсутствует на складе
