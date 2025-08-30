# class BankAccount:
#     def __init__(self, account_number):
#         self.account_number = account_number
#         # self._balance = balance 
#         self._balance = 500 

#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount

#     def withdraw(self, amount):
#         if  amount <= self._balance:
#             self._balance -= amount
#         else:
#             print("Insufficient balance.")

#     def get_balance(self):
#         return self._balance

# # SavingsAccount subclass
# class SavingsAccount(BankAccount):
#     def __init__(self, account_number, interest_rate=0.02):
#         super().__init__(account_number)
#         self.interest_rate = interest_rate

#     def calculate_interest(self):
#         return self._balance * self.interest_rate

# # CurrentAccount subclass
# class CurrentAccount(BankAccount):
#     def __init__(self, account_number, min_balance=500):
#         super().__init__(account_number)
#         self.min_balance = min_balance

#     def withdraw(self, amount):
#         if amount <= (self._balance - self.min_balance):
#             self._balance -= amount
#         else:
#             print("Cannot withdraw. Minimum balance requirement not met.")

# acc = BankAccount(5678457364)
# accsavings = SavingsAccount(BankAccount)
# acccurrent = CurrentAccount(BankAccount)

# accsavings.deposit(500)
# print (accsavings.get_balance())
# print(accsavings.calculate_interest())

# acccurrent.deposit(2000)
# acccurrent.withdraw(500)
# print (acccurrent.get_balance())

# ----------------------------------------------------------------------------------------------

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def calculate_salary(self):
#         return self.salary


# class RegularEmployee(Employee):
#     def __init__(self, name, salary, bonus=0):
#         super().__init__(name, salary)
#         self.bonus = bonus

#     def calculate_salary(self):
#         return self.salary + self.bonus


# class ContractEmployee(Employee):
#     def __init__(self, name, salary, contract_duration):
#         super().__init__(name, salary)
#         self.contract_duration = contract_duration  

#     def calculate_salary(self):
#         return self.salary  


# class Manager(Employee):
#     def __init__(self, name, salary, allowance=0):
#         super().__init__(name, salary)
#         self.allowance = allowance

#     def calculate_salary(self):
#         return self.salary + self.allowance

# emp_01 = RegularEmployee("Alice", 50000, bonus=5000)
# emp_02 = ContractEmployee("Bob", 40000, contract_duration=12)
# emp_03 = Manager("Charlie", 60000, allowance=8000)


# print(f"Regular Employee: {emp_01.name}, Total Salary: {emp_01.calculate_salary()}")
# print(f"Contract Employee: {emp_02.name}, Total Salary: {emp_02.calculate_salary()}")
# print(f"Manager: {emp_03.name}, Total Salary: {emp_03.calculate_salary()}")

# ----------------------------------------------------------------------------------------


# class Vehicle:
#     def __init__(self, model, rental_rate):
#         self.model = model
#         self.rental_rate = rental_rate

#     def calculate_rental(self, duration):
       
#         return self.rental_rate * duration


# class Car(Vehicle):
#     def __init__(self, model, rental_rate, ac):
#         super().__init__(model, rental_rate)
#         self.ac = ac  

#     def calculate_rental(self, duration):
       
#         rate = self.rental_rate * (1.1 if self.ac else 1)
#         return rate * duration


# class Bike(Vehicle):
#     def __init__(self, model, rental_rate, helmet_included):
#         super().__init__(model, rental_rate)
#         self.helmet_included = helmet_included

#     def calculate_rental(self, duration):
        
#         extra = 50 if self.helmet_included else 0
#         return self.rental_rate * duration + extra

# # Subclass Truck
# class Truck(Vehicle):
#     def __init__(self, model, rental_rate, capacity_tons):
#         super().__init__(model, rental_rate)
#         self.capacity_tons = capacity_tons

#     def calculate_rental(self, duration):
        
#         return self.rental_rate * duration * self.capacity_tons


# vehicles = [
#     Car("Sedan", 1000, True),
#     Bike("MountainBike", 300, False),
#     Truck("MiniTruck", 1500, 3)
# ]

# for v in vehicles:
#     print(f"{v.model} Rental for 2 days: Rs. {v.calculate_rental(2)}")
