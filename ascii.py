#
lines = open("landscape2.txt").read().splitlines()

#
x, y = map(int, input("Please, enter the coordinates (x,y):\n").split(","))
n = int(input("Please, enter the square size:\n"))

#
if x < 0 or y < 0 or y + n > len(lines) or x + n > len(lines[0]):
    print("ERROR!! the square to analyze is out of limits.")
else:
    # 
    counts = {}
    for row in range(y, y + n):
        for col in range(x, x + n):
            ch = lines[row][col]
            counts[ch] = counts.get(ch, 0) + 1

    #
    for ch in sorted(counts, key=counts.get, reverse=True):
        percent = (counts[ch] / (n * n)) * 100
        print(f"{ch}-> {percent:4.1f}%")
