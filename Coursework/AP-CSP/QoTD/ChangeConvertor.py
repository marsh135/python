change = input("How much change is due: ")
clean = change.replace(".","")
while True:
    try:
        change= int(clean)
        temp = change
        break
    except ValueError:
        print("Not an integer")
        change = input("How much change is due: ")
coins = {
    "Twenties":[2000,0],
    "Tens":[1000,0],
    "Fives":[500,0],
    "Dollars":[100,0],
    "Quarters":[25,0],
    "Dimes":[10,0],
    "Nickels":[5,0],
    "Pennies":[1,0]
}
for key in coins:
    coins[key][1] = change//coins[key][0]
    change = change%coins[key][0]
for key in coins:
    print(coins[key][1] ,"x", key)
print(f"Total Change: ${temp/100:.2f}")
