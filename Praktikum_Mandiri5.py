class Product:
    """Produk dengan harga yang dilindungi (private) dan diakses via @property."""

    def __init__(self, name, price):
        self.name = name
        self.price = price  

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Harga tidak boleh negatif!")
        self.__price = value


class Account:
    """Akun dengan saldo private yang tidak boleh bernilai negatif."""

    def __init__(self, balance=0):
        self.balance = balance  

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount < 0:
            raise ValueError("Saldo tidak boleh negatif!")
        self.__balance = amount

    def purchase_product(self, product):
        # Validasi tipe objek
        if not isinstance(product, Product):
            raise TypeError("Hanya objek Product yang dapat dibeli!")
        if self.__balance < product.price:
            raise ValueError("Saldo tidak cukup!")
        self.__balance -= product.price


class Employee:
    """Karyawan dengan gaji yang divalidasi melalui @property."""

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary  
    @property
    def salary(self):
        return self.__salary

    @salary.setter
    def salary(self, value):
        if value < 0:
            raise ValueError("Gaji tidak boleh negatif!")
        self.__salary = value


class Company:
    """Perusahaan dengan data karyawan yang dienkapsulasi."""

    def __init__(self, name):
        self.name = name
        self.__employees = []  

    def add_employee(self, employee):
        if not isinstance(employee, Employee):
            raise TypeError("Hanya objek Employee yang dapat ditambahkan!")
        self.__employees.append(employee)

    def get_employees(self):
        return list(self.__employees)

    def __calculate_payroll(self):
        return sum(emp.salary for emp in self.__employees)

    def show_payroll(self):
        total = self.__calculate_payroll()
        print(f"Total payroll {self.name}: Rp{total:,}")

if __name__ == "__main__":
    akun = Account(100)
    produk = Product("Buku", 30)
    akun.purchase_product(produk)
    print("Saldo setelah pembelian:", akun.balance)

    try:
        akun.balance = -50
    except ValueError as e:
        print("Error:", e)

    perusahaan = Company("PT Delta")
    perusahaan.add_employee(Employee("Jessica", 8000000))
    perusahaan.add_employee(Employee("Christian", 4000000))
    perusahaan.show_payroll()

    try:
        perusahaan.add_employee("Rebecca")  
    except TypeError as e:
        print("Error:", e)

    try:
        perusahaan.__calculate_payroll()
    except AttributeError:
        print("Error: __calculate_payroll() bersifat private!")
