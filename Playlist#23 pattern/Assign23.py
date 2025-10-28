rows = 3
cols = 6

for i in range(rows):
    row = ""
    for j in range(cols):
        if (i + j) % 2 == 0:
            row += "$"
        else:
            row += "#"
    print(row)
