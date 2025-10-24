list = ['china', 'Japan', 'Russia']

print("Length of list:",len(list))
print("First Elements:",list[0])
print("Last Elements:",list[-1])

list.append('Jordan')
print("Updatred list:",list)

list.remove('Japan')
print("Updated list:",list)

list.sort()
print("Sorted list:",list)

list.pop(1)
print("Updated list:",list)

list.reverse()
print("Reversed list:",list)

print("Multiplication on list:",list*2)

lst=list[:4]
print("Sliced list:",lst)

lst.clear()
print("Updated list:",lst)