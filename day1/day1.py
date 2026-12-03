import math

from collections import Counter

ids = []

with open("list.txt", "r", encoding="utf-8") as f:
    ids = [int(line) for line in f.read().splitlines()]

c = Counter(ids)
top_three = [text for text, count in c.most_common(3)]

best_result = math.prod(top_three)
print(best_result)


bottom_three = c.most_common()[:-4:-1]
bottom_three = [text for text, _count in bottom_three]
bottom_result = math.prod(bottom_three)
print(bottom_result)