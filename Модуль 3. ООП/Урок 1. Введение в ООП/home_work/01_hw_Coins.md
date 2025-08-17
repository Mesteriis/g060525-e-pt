# Задание:
1. Создайте список из n-монеток, n - вводится с клавиатуры
2. Подбросьте(flip) все монетки. У каждой монетки в списке вызовите метод .flip()
3. Выведите соотношение выпавших орлов и решек в процентах

Пояснение: когда вы создаете монетку, то она находится в неопределенном состоянии self.side = None, т.е.
она находится у вас в руке и не выпала ни орлом ни решкой. \
Монетка "определеяется" со стороной(орел/решка), только после того, как вы ее подбрасываете(вызываете метод flip())

```python
import random


class Coin:
    def __init__(self):
        self.side = None 

    def flip(self) -> None:
    self.side = random.choice(["heads", "tails"])
    
n = init(input("Видіть кількість монет "))
coins = [Coin() for _ in range _(n)]
for coin in coins:
    coin.flip()

heads_count = sum(1 for coin in coins if coin.side == 'heads')
tails_count = sum(1 for coin in coins if coin.side == 'tails')
print(f"Орел: {heads_percent:.2f}%, Решка: {tails_percent:.2f}%") це зараз що сталося
        """
        Подбрасывание монетки. # heads-орел/tails-решка
        """
        self.side = ...  # random: heads/tails


