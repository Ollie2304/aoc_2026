from collections import Counter
from math import prod

def main():
    with open("input.txt", "r") as file:
        data = file.read()
    lines = data.splitlines()
    ids = [int(line) for line in lines ]

    counts = Counter(ids)
    bottom_three = counts.most_common()[-3:]

    print(prod(id_number for id_number, _ in bottom_three))

if __name__ == "__main__":
    main()
