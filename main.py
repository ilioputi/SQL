class Product:
    """
    Класс, представляющий товар в магазине.
    """
    def __init__(self, name, price, quantity, category=None, discount=0):
        """
        Инициализация товара.

        Args:
            name (str): Название товара.
            price (float): Цена товара.
            quantity (int): Количество товара в наличии.
            category (str, optional): Категория товара. Defaults to None.
            discount (float, optional): Скидка на товар в процентах (0-100). Defaults to 0.
        """
        if not (0 <= discount <= 100):
            raise ValueError("Скидка должна быть в диапазоне от 0 до 100.")

        self.name = name
        self.price = price
        self.quantity = quantity
        self.category = category
        self.discount = discount

    def get_discounted_price(self):
        """
        Вычисляет цену товара со скидкой.

        Returns:
            float: Цена товара со скидкой.
        """
        return self.price * (1 - self.discount / 100)

    def __str__(self):
        """
        Возвращает строковое представление товара.
        """
        return f"{self.name} (Цена: {self.price}, Количество: {self.quantity}, Скидка: {self.discount}%)"


class Customer:
    """
    Класс, представляющий покупателя.
    """
    def __init__(self, name, email, balance):
        """
        Инициализация покупателя.

        Args:
            name (str): Имя покупателя.
            email (str): Email покупателя.
            balance (float): Баланс покупателя.
        """
        self.name = name
        self.email = email
        self.balance = balance
        self.purchase_history = [] 

    def __str__(self):
        """
        Возвращает строковое представление покупателя.
        """
        return f"Имя: {self.name}, Email: {self.email}, Баланс: {self.balance}"

    def add_to_history(self, cart):
         """
         Добавляет информацию о покупке в историю.
         """
         self.purchase_history.append({
             'products': [product.name for product in cart.items], 
             'total_cost': cart.calculate_total()
         })


class Cart:
    """
    Класс, представляющий корзину покупок.
    """
    def __init__(self, customer):
        """
        Инициализация корзины.

        Args:
            customer (Customer): Покупатель, которому принадлежит корзина.
        """
        self.customer = customer
        self.items = {} 

    def add_product(self, product, quantity=1):
        """
        Добавляет товар в корзину.

        Args:
            product (Product): Товар, который нужно добавить.
            quantity (int, optional): Количество товара. Defaults to 1.
        """
        if product.quantity >= quantity:
            if product in self.items:
                self.items[product] += quantity
            else:
                self.items[product] = quantity
            product.quantity -= quantity
            print(f"Товар '{product.name}' добавлен в корзину. Осталось на складе: {product.quantity}")
        else:
            print(f"Недостаточно товара '{product.name}' на складе.")


    def remove_product(self, product, quantity=1):
        """
        Удаляет товар из корзины.

        Args:
            product (Product): Товар, который нужно удалить.
            quantity (int, optional): Количество товара. Defaults to 1.
        """
        if product in self.items:
            if self.items[product] > quantity:
                self.items[product] -= quantity
                product.quantity += quantity
                print(f"Удалено {quantity} шт. товара '{product.name}' из корзины.  Возвращено на склад: {product.quantity}")
            else:
                product.quantity += self.items[product]
                del self.items[product]
                print(f"Товар '{product.name}' удален из корзины. Возвращено на склад: {product.quantity}")
            return
        print(f"Товар '{product.name}' не найден в корзине.")



    def calculate_total(self):
        """
        Вычисляет общую стоимость товаров в корзине с учетом скидок.

        Returns:
            float: Общая стоимость.
        """
        total = 0
        for product, quantity in self.items.items():
            total += product.get_discounted_price() * quantity 
        return total


    def checkout(self):
        """
        Оформляет заказ. Проверяет баланс покупателя и списывает деньги.

        Returns:
            bool: True, если заказ успешно оформлен, False, если недостаточно средств.
        """
        total_cost = self.calculate_total()
        if self.customer.balance >= total_cost:
            self.customer.balance -= total_cost
            self.customer.add_to_history(self)  
            self.items = {} 
            print("Заказ успешно оформлен.")
            print(f"Остаток на балансе: {self.customer.balance}")
            return True
        else:
            print("Недостаточно средств для оформления заказа.")
            return False

    def __str__(self):
        """
        Возвращает строковое представление корзины.
        """
        if not self.items:
            return "Корзина пуста."
        else:
            cart_string = "Содержимое корзины:\n"
            for product, quantity in self.items.items():
                cart_string += f"- {product.name} (Кол-во: {quantity}, Цена со скидкой: {product.get_discounted_price():.2f})\n"
            cart_string += f"Общая стоимость: {self.calculate_total():.2f}"
            return cart_string


if __name__ == '__main__':
 
    product1 = Product("Футболка", 500, 10, discount=10)
    product2 = Product("Джинсы", 1500, 5)
    product3 = Product("Книга", 300, 20, category="Книги", discount=5)


    customer1 = Customer("Иван", "ivan@example.com", 2000)


    cart1 = Cart(customer1)

    cart1.add_product(product1, 2)
    cart1.add_product(product2)
    cart1.add_product(product3, 3)

    print(cart1)
    cart1.checkout()


    print(f"История покупок {customer1.name}: {customer1.purchase_history}")


    cart1.add_product(product1, 15) 

    cart1.add_product(product1, 1)
    print(cart1)
    cart1.remove_product(product1)
    print(cart1)