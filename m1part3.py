
#Part 1
print("--- Part 1 ---")

def student_discount(price):
    return price * 0.90


def regular_discount(price):
    return price * 0.95


original_price = 10
final_price = student_discount(regular_discount(original_price))

print(f"Original price: {original_price}")
print(f"Both discounts applied price: {final_price}")
print("---------------")

#Part 2
print("--- Part 2 ---")
x = 5
result = (lambda x: x * (x+5) ** 2)(x)

print(f"The result of x*(x+5)^2 where x={x} is: {result}")
print("---------------")

#Part 3
print("--- Part 3 ---")
prices = [2.50, 5.00, 7.50, 9.00]

def discount(price):
    return price * 0.9

discounted_prices = list(map(discount, prices))
print(discounted_prices)
print("---------------")

#Part 4
print("--- Part 4 ---")

class Computer:
    def __init__(self):
        self.brand = None
        self.processor = None
        self.ram = None

    def getspecs(self):
        self.brand = input("Enter the brand: ")
        self.processor = input("Enter the processor: ")
        self.ram = input("Enter the RAM size (GB): ")

    def displayspecs(self):
        print("\n--- Computer Specs ---")
        print(f"Brand: {self.brand}")
        print(f"Processor: {self.processor}")
        print(f"RAM: {self.ram} GB")


class Desktop(Computer):
    def __init__(self):
        super().__init__()
        self.monitor_size = None

    def get_desktop_specs(self):
        self.monitor_size = input("Enter the monitor size (inches): ")

    def display_desktop_specs(self):
        print(f"Monitor Size: {self.monitor_size} inches")


class Laptop(Computer):
    def __init__(self):
        super().__init__()
        self.weight = None

    def get_laptop_specs(self):
        self.weight = input("Enter the laptop weight (kg): ")

    def display_laptop_specs(self):
        print(f"Laptop Weight: {self.weight} kg")

l1 = Laptop()

l1.getspecs()
l1.displayspecs()

l1.get_laptop_specs()
l1.display_laptop_specs()
print("---------------")

#Part 5
print("--- Part 5 ---")
class Number:
    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        return self.value + other.value

n1 = Number(5)
print("N1 = 5")
n2 = Number(7)
print("N2 = 7")

result = n1 * n2
print(f"Result of n1 * n2 (but actually adds): {result}")


