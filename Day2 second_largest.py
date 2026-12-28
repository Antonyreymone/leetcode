l1=[20,56,78,90,12,34]
largest=l1[0]
second_largest=l1[0]
for i in l1:
    if i>largest:
        second_largest=largest
        largest=i
    elif i>second_largest and i!=largest:
        second_largest=i
print("The second largest number in the list is:",second_largest)
