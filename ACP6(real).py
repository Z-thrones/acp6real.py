a = int(input("Enter a number"))
b = int(input("Enter another number"))
c = int(input("Enter anoter number"))

print(f"Before swap: a = {a}, b = {b}, c = {c}")

a, b, c = c, a, b  # The values on the right are assigned to variables on the left

print(f"After cyclic swap : a = {a}, b = {b}, c = {c}")

# Output:
# Before swap: a = 10, b = 20, c = 30
# After cyclic swap (c, a, b): a = 30, b = 10, c = 20
