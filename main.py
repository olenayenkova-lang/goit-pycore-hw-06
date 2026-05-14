from collections import UserDict


class Field:
    """
    Базовий клас для полів запису.
    """

    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    """
    Клас для зберігання імені контакту.
    """
    pass


class Phone(Field):
    """
    Клас для зберігання номера телефону.
    Має валідацію: номер повинен містити 10 цифр.
    """

    def __init__(self, value):

        # Перевірка номера телефону
        if not value.isdigit() or len(value) != 10:
            raise ValueError(
                "Phone number must contain exactly 10 digits."
            )

        super().__init__(value)


class Record:
    """
    Клас для зберігання інформації про контакт.
    """

    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone_number):
        """
        Додає телефон до списку телефонів.
        """

        phone = Phone(phone_number)
        self.phones.append(phone)

    def remove_phone(self, phone_number):
        """
        Видаляє телефон зі списку.
        """

        phone = self.find_phone(phone_number)

        if phone:
            self.phones.remove(phone)

    def edit_phone(self, old_number, new_number):
        """
        Редагує існуючий номер телефону.
        """

        phone = self.find_phone(old_number)

        if phone:
            self.phones.remove(phone)
            self.add_phone(new_number)
        else:
            raise ValueError("Phone number not found.")

    def find_phone(self, phone_number):
        """
        Шукає телефон у списку телефонів.
        """

        for phone in self.phones:
            if phone.value == phone_number:
                return phone

        return None

    def __str__(self):
        phones = "; ".join(phone.value for phone in self.phones)

        return (
            f"Contact name: {self.name.value}, "
            f"phones: {phones}"
        )


class AddressBook(UserDict):
    """
    Клас для зберігання та керування контактами.
    """

    def add_record(self, record):
        """
        Додає запис до адресної книги.
        """

        self.data[record.name.value] = record

    def find(self, name):
        """
        Пошук запису за ім'ям.
        """

        return self.data.get(name)

    def delete(self, name):
        """
        Видалення запису за ім'ям.
        """

        if name in self.data:
            del self.data[name]


# =========================
# Приклад використання
# =========================

# Створення нової адресної книги
book = AddressBook()

# Створення запису для John
john_record = Record("John")
john_record.add_phone("1234567890")
john_record.add_phone("5555555555")

# Додавання запису John до адресної книги
book.add_record(john_record)

# Створення та додавання нового запису для Jane
jane_record = Record("Jane")
jane_record.add_phone("9876543210")
book.add_record(jane_record)

# Виведення всіх записів
for name, record in book.data.items():
    print(record)

# Редагування телефону John
john = book.find("John")
john.edit_phone("1234567890", "1112223333")

print(john)

# Пошук телефону
found_phone = john.find_phone("5555555555")
print(f"{john.name}: {found_phone}")

# Видалення запису Jane
book.delete("Jane")

print("\nПісля видалення Jane:")

for name, record in book.data.items():
    print(record)