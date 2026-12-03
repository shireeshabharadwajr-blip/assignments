n = 5  # Size factor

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