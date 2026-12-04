
def rounded_coins(change):
  change = round(change/5)*5
  count["Quarters"] =  int(change//coins["q"])
  change =  change%coins["q"]
  count["Dimes"] = int(change // coins["d"])
  change = change % coins["d"]
  count["Nickels"] = int(change // coins["n"])
  change = change % coins["n"]

def coin_change(change):
  count["Quarters"] =  int(change//coins["q"])
  change =  change%coins["q"]
  count["Dimes"] = int(change // coins["d"])
  change = change % coins["d"]
  count["Nickels"] = int(change // coins["n"])
  change = change % coins["n"]
  count["Pennies"] =  int(change)

coins={
    'q':25,
    'd':10,
    'n':5,
    'p':1
}
count = {
    'Quarters':0,
    'Dimes':0,
    'Nickels':0,
    'Pennies':0
}

rounding = ""
while rounding != "Y" or rounding !="N":
  rounding = input("Are you rounding off of pennies? (Y/N):  \n>>").strip().upper()
  change = input("How many cents of change do you need?:\nEnter a whole number >>")
  try:
    change = int(change)
    break
  except ValueError:
          print("Invalid input. Please enter a whole number.")

if rounding =="Y":
  rounded_coins(change)
else:
  coin_change(change)

for i in count:
    print(i,": ", count[i])

