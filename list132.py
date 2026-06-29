from collections import Counter
mang = [1,2,3,4,2,5,6,2,7,1,3,2]
mangCounter = Counter(mang)
print(mangCounter.most_common(1)[0][1])