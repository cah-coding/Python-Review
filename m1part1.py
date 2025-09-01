import math

#Part 1
print("--- Part 1 ---")
print("What is your principle: ")
principle = input()
p = int(principle)

print("For how many years: ")
numberOfYears = input()
n = int(numberOfYears)

print("At what rate of interest: ")
rateOfInterest = input()
r = int(rateOfInterest)

simpleInterest = (p * n * r) / 100
print("Your simple interest is: " + str(simpleInterest))
print("---------------")

#Part 2
print("--- Part 2 ---")
favoriteFood = ["spaghetti", "cake", "steak", "burgers", "fries"]

print("Third element in the list: " + favoriteFood[2])
favoriteFood.append("cookie")
favoriteFood.append("salad")

favoriteFood.insert(3, "tacos")


print("My favorite food list: ")
for x in favoriteFood:
    print(x)
print("---------------")

#Part 3
print("--- Part 3 ---")
for x in range(5):
    print("I am a programmer")

def square_values():
    for x in range(1, 10):
        print(x * x)

square_values()
print("---------------")













