
class Category:

    def __init__(self, name):
        self.name = name


class Movement:

    def __init__(self, title, amount, category, movement_type):
        self.title = title
        self.amount = amount
        self.category = category
        self.movement_type = movement_type


class FinanceManager:

    def __init__(self):
        self.categories = []
        self.movements = []

    def add_category(self, name):
        name = name.strip()

        if name == "":
            raise ValueError("Category name cannot be empty.")

        for category in self.categories:
            if category.name.lower() == name.lower():
                raise ValueError("Category already exists.")

        category = Category(name)
        self.categories.append(category)

    def get_category_names(self):
        category_names = []

        for category in self.categories:
            category_names.append(category.name)

        return category_names

    def find_category(self, name):
        for category in self.categories:
            if category.name == name:
                return category

        raise ValueError("Category does not exist.")

    def validate_amount(self, amount):
        try:
            amount = float(amount)
        except ValueError:
            raise ValueError("Amount must be a valid number.")

        if not amount > 0 or amount == float("inf"):
            raise ValueError("Amount must be a positive and finite number.")

        return amount

    def add_movement(self, title, amount, category_name, movement_type):
        if len(self.categories) == 0:
            raise ValueError("Please add a category first.")

        title = title.strip()

        if title == "":
            raise ValueError("Title cannot be empty.")

        amount = self.validate_amount(amount)
        category = self.find_category(category_name)

        if movement_type != "Income" and movement_type != "Expense":
            raise ValueError("Invalid movement type.")

        movement = Movement(title, amount, category, movement_type)
        self.movements.append(movement)

    def get_movements(self):
        movements = []

        for movement in self.movements:
            movement_data = [
                movement.title,
                movement.amount,
                movement.category.name,
                movement.movement_type
            ]

            movements.append(movement_data)

        return movements
