print("Please type numbers separated by spaces and press Enter:")
numbers = list(map(int, input().split()))

print("Output of even numbers is:")
for i in numbers:
    if i % 2 == 0:
        print(i, end=' ')
