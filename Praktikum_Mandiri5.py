class Product:
    """Produk dengan harga private yang dicek lewat @property."""

    def __init__(self, name, price):
        self.name = name
        self.price = price  # otomatis memanggil setter

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Harga produk tidak boleh negatif!")
        self.__price = value


class Account:
    """Akun dengan saldo private yang tidak boleh negatif."""

    def __init__(self, balance=0):
        self.balance = balance  # otomatis memanggil setter

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Saldo tidak boleh negatif!")
        self.__balance = amount

    def purchase_product(self, product):
        if not isinstance(product, Product):
            raise TypeError("Yang dibeli harus berupa objek Product!")
        if product.price > self.__balance:
            raise ValueError("Saldo tidak mencukupi!")
        self.__balance -= product.price


class Employee:
    """Karyawan dengan gaji private yang dicek lewat @property."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary  # otomatis memanggil setter

    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Gaji tidak boleh negatif!")
        self.__salary = value


class Company:
    """Perusahaan dengan daftar karyawan yang private."""

    def __init__(self, name):
        self.name = name
        self.__employees = []

    def add_employee(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("Yang ditambahkan harus berupa objek Employee!")
        self.__employees.append(employee)

    def get_employees(self):
        return list(self.__employees)

    def __calculate_payroll(self):
        return sum(emp.salary for emp in self.__employees)

    def show_employees(self):
        for emp in self.__employees:
            print(f"- {emp.name}: Rp{emp.salary:,}")

    def show_payroll(self):
        print(f"Total gaji {self.name}: Rp{self.__calculate_payroll():,}")


if __name__ == "__main__":
    akun = Account(200000)
    novel = Product("Novel", 45000)
    akun.purchase_product(novel)
    print("Saldo setelah beli novel:", akun.balance)

    try:
        akun.balance = -10000
    except ValueError as e:
        print("Error:", e)

    try:
        akun.purchase_product(Product("Laptop", 5000000))
    except ValueError as e:
        print("Error:", e)

    perusahaan = Company("PT Delta Digital")
    perusahaan.add_employee(Employee("Jessica", 8000000))
    perusahaan.add_employee(Employee("Christian", 6500000))
    perusahaan.show_employees()
    perusahaan.show_payroll()

    try:
        perusahaan.add_employee("Rebecca")
    except TypeError as e:
        print("Error:", e)

    try:
        perusahaan.__calculate_payroll()
    except AttributeError:
        print("Error: __calculate_payroll() bersifat private!")
