numbers = [1, 2, 2, 3, 3, 3, 4]
count_dict = {}
for num in numbers:
    count_dict[num] = numbers.count(num)
print(count_dict)
