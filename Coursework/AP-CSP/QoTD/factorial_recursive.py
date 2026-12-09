def factorial(num):
    if num == 1: return 1
    return num* factorial(num-1)

num = input("Please enter a number: ")

fact = 1
while True:
    try:
        num = int(num)
        break
    except ValueError:
        print("Not a valid number!")
        num = input("Please enter a number: ")
print(f"Recursive: {factorial(num)}")