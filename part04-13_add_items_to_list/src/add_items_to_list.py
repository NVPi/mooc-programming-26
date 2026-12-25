n_items = int(input("How many items to add: "))
items = []
i = 0
while i < n_items:
    i += 1
    item = int(input(f"item {i} value :"))
   
    items.append(item)
    if n_items == i:
        break
print(items)
