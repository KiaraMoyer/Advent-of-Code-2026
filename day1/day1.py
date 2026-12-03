import math

from collections import Counter

ids = []

with open("input.txt", "r", encoding="utf-8") as f:
    ids = [int(line) for line in f.read().splitlines()]

c = [text for text, count in Counter(ids).most_common()]
best_result = math.prod(c[:3])
print(best_result)

bottom_result = math.prod(c[:-4:-1])
print(bottom_result)