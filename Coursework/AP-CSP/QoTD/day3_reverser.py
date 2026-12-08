#collect input from the user
ui = input(">>")
#reverse it
mlist = []
for l in ui:
    mlist.insert(0, l)
out = "".join(mlist)
print(out)
if(out == ui):
    print("IS A PALINDROME")
'''
for i in range(len(ui)-1, -1 ,-1 ):
    print(ui[i], end="")
'''









'''
ind = 1

for i in num:
    c =  num[-ind]
    ind = ind+1
    print(c)



letters = []

for n in num:
    letters.insert(0, n)
out = "".join(letters)
print(out)

if out == num:
    print("PALINDROME")
else:
    print("NOT PAL")

for n in range(len(num)-1, -1,-1):
    print(num[n], end = "")
'''