user = input("Please type a string: ")
output = []
out= ""
for i in range(len(user)-1, -1, -1):
    out+= user[i]
print(out)
if user == out:
    print("PALINDROME")
else:
    print("NaP")








"""
for letter  in ui:
    output.insert(0, letter)
out = "".join(output)
print(out)
"""


#optionally: is it a palindrome?