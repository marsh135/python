num = input("Please enter a number: ")
fact = 1
while True:
    try:
        num = int(num)
        break
    except ValueError:
        print("Not a valid number!")
        num = input("Please enter a number: ")
for i in range(num, 0, -1):
    fact = fact* i

print(f"{num}! = {fact}")