
#Part 1
print("--- Part 1 ---")
def bmi_calculator(weight, height):
    bmi = weight / (height ** 2)
    return bmi

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

bmi =  bmi_calculator(weight, height)

print("bmi: " + str(bmi))
print("---------------")

#Part 2
print("--- Part 2 ---")

def divide(num1, num2):
    if num2 == 0:
        raise ValueError("Can't divide by 0!")
    return num1 / num2

num1 = int(input("Enter num1: "))
num2 = int(input("Enter num2: "))

try:
    result = divide(num1, num2)
    print(f"{num1} / {num2} = {result}")
except ValueError as e:
    print(e)

print("---------------")

#Part 3
print("--- Part 3 ---")
with open("demo.txt", "a") as f:
    f.write("Hello CS3620 Challenge 2 Assignment")

with open("demo.txt") as f:
    print(f.read())

print("---------------")

with open("demo.txt", "a") as f:
    f.write("\nNew line text!")

with open("demo.txt") as f:
    print(f.read())

print("---------------")

#Part 4
print("--- Part 4 ---")
products = {
    "apple": 0.99,
    "banana": 0.59,
    "bread": 2.50,
    "milk": 1.75,
    "eggs": 3.20
}

# Ask user for a product
product_name = input("Enter the product name: ").lower()

# Check if the product exists in the dictionary
if product_name in products:
    print(f"The price of {product_name} is ${products[product_name]:.2f}")
else:
    print("Sorry, that product is not available.")

print("---------------")

#Part 5
print("--- Part 5 ---")

numbers = list(range(1, 101))

for i in numbers:
    if i % 2 != 0:
        print(i)

print("---------------")














