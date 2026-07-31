import array as arr
snackbox1 = {"Biscuits", "Cookies", "Biscuits", "Juice", "Bananas"}
snackbox2 = {"Cookies", "Toast", "Toast", "Burger"}
print("Snack Box 1:", snackbox1)
print("Snack Box 2:", snackbox2)

snackbox1.add("Apples")
print("Snack Box 1 after adding Apples:", snackbox1)

commonsnacks = snackbox1.intersection(snackbox2)
print("Snacks in both boxes:", commonsnacks)

snackcounts = arr.array('i', [4, 6, 3, 5])
print("Snack counts array:", snackcounts)

snackcounts.insert(0, 2)
snackcounts.append(7)
print("Snack counts after adding items:", snackcounts)

countof5 = snackcounts.count(5)
print("Number of times 5 appears:", countof5)

snackcounts.reverse()
print("Reversed snack counts array:", snackcounts)

print("Snack Counter")
print("Snack Box 1:", snackbox1)
print("Snack Box 2:", snackbox2)
print("Shared snacks:", commonsnacks)
print("Snack counts:", snackcounts)
