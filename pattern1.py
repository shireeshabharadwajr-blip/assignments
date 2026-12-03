n = 5
print("Increasing Right Triangle")
for i in range(1, n + 1):
  print("*" * i)

print("    ")

n = 5
print("Decreasing Right Triangle")

for i in range(n, 0, -1):
  print("*" * i)

print("    ")

n = 5
print("Right-Aligned Increasing Triangle")
for i in range(1, n + 1):
  print(" " * (n - i) + "*" * i)

print("    ")

n = 5
print("Right-Aligned Decreasing Triangle")
for i in range(n, 0, -1):
  print(" " * (n - i) + "*" * i)

print("    ")

n = 5
print("Full Pyramid")
for i in range(1, n + 1):
  print(" " * (n - i) + "*" * (2 * i - 1))

print("  ")

n = 5
print("Inverted Pyramid")
for i in range(n, 0, -1):
  print(" " * (n - i) + "*" * (2 * i - 1))

print("  ")

n=5
print("Diamond")
#upper inverted pyramid
for i in range(1, n + 1):
  print(" " * (n - i) + "*" * (2 * i - 1))
# Lower inverted pyramid
for i in range(n - 1, 0, -1):
  print(" " * (n - i) + "*" * (2 * i - 1))

print("  ")

n=5
print("square Patterns")
print("Solid sqaure")
n = 5
for i in range(n):
  print("*" * n)

print("  ")

n = 5
print("Hollow Square")
for i in range(n):
  if i == 0 or i == n - 1:
    print("*" * n)
  else:
    print("*" + " " * (n - 2) + "*")

print("  ")

n = 5
print("Number Square")
for i in range(n):
  for j in range(1, n + 1):
    print(j, end="")
  print()

print(" ")

n = 5
print("Same number Square")
for i in range(1, n + 1):
  print(str(i) * n)

print("  ")

print("Number Patterns")
print("Increasing Number triangle")
n = 5
for i in range(1, n + 1):
  for j in range(1, i + 1):
    print(j, end="")
  print()

print("  ")

n = 5
print("Decreasing Number triangle")
for i in range(n, 0, -1):
  for j in range(1, i + 1):
    print(j, end="")
  print()

print("  ")

n = 5
print(" repaeted Number Triangle")
for i in range(1, n + 1):
  print(str(i) * i)

print("  ")

n = 5
print("Reverse Number Traingle")
for i in range(n, 0, -1):
  for j in range(n, i - 1, -1):
    print(j, end="")
  print()

print("  ")

n = 4
num = 1
print("Continuous Number traingle")
for i in range(1, n + 1):
  for j in range(i):
    print(num, end=" ")
    num += 1
  print()

print("  ")

n = 5
print("Number pyramid pattern")
for i in range(1, n + 1):
  print(" " * (n - i), end="")
  for j in range(1, i + 1):
    print(j, end="")
  for j in range(i - 1, 0, -1):
    print(j, end="")
  print()

print("  ")

n = 5
print("alphabet patterns")
print("Increasing alphabet triangle")
for i in range(1, n + 1):
  for j in range(i):
    print(chr(65 + j), end=" ")
  print()

print("  ")

n = 5
print("Repeated alphabet traingle")
for i in range(1, n + 1):
  print(chr(64 + i) * i)

print("  ")

n = 5
val = 65
print("Continuous Alphabet Triangle")
for i in range(1, n + 1):
  for j in range(i):
    print(chr(val), end="")
    val += 1
  print()

print("  ")

n = 5
print("Reverse Alphabet Triangle")
for i in range(n, 0, -1):
  for j in range(i):
    print(chr(65 + j), end="")
  print()

print(" ")

n = 5
print("Special patterns")
print("X Pattern")
for i in range(n):
  for j in range(n):
    if j == i or j == n - i - 1:
      print("*", end="")
    else:
      print(" ", end="")
  print()

print("  ")

n = 5
print("Plus pattern")
mid = n // 2
for i in range(n):
  for j in range(n):
    if i == mid or j == mid:
      print("*", end="")
    else:
      print(" ", end="")
  print()

print("  ")
n = 5  # Size factor
print("Hollow Diamond")
# Upper part of the hollow diamond
for i in range(n // 2 + 1):
  for j in range(n - i - 1):
    print(" ", end="")
  for j in range(2 * i + 1):
    if j == 0 or j == 2 * i:
      print("*", end="")
    else:
      print(" ", end="")
  print()

# Lower part of the hollow diamond
for i in range(n // 2 - 1, -1, -1):
  for j in range(n - i - 1):
    print(" ", end="")
  for j in range(2 * i + 1):
    if j == 0 or j == 2 * i:
      print("*", end="")
    else:
      print(" ", end="")
  print()
print("")

n = 5
print("Hourglass pattern")
# Upper inverted triangle
for i in range(n, 0, -1):
  print(" " * (n - i) + "*" * (2 * i - 1))
# Lower triangle
for i in range(2, n + 1):
  print(" " * (n - i) + "*" * (2 * i - 1))

print("  ")

print("Logic & Array/String Manipulation")
print("Filtering based on Condition")
numbers = [12, 45, 7, 23, 56, 18, 90]
large_numbers = [num for num in numbers if num > 21]
print("Input: numbers =", numbers)
print("large_numbers =", large_numbers)

print("  ")


print("Reversing a String with For Loop")
original_str = "Python"
reversed_str = ""
for char in original_str:
  reversed_str = char + reversed_str
print("original_str =", f'"{original_str}"')
print('reversed_str =', f'"{reversed_str}"')

print("  ")