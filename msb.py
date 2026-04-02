# # task1 
num = list(map(int, input().split()))
result = []
for n in num:
    if n % 2 == 0:
        result.append(n * 2)
print(*result)

#task2
s = input()
best = s[0]
cur = s[0]
for i in range(1, len(s)):
    if s[i] > s[i-1]:
        cur = cur + s[i]
    else:
        cur = s[i]
    if len(cur) > len(best):
        best = cur
print(best)

#task3
words = input().split()
count = {}
for word in words:
    if word in count:
        count[word] += 1
    else:
        count[word] = 1
for word in count:
 print(word + ": " + str(count[word]))

 #task4 
words = input().split()
long = words[0]
for word in words:
    if len(word) > len(long):
        long = word
print(long)

#task5 
s = input()
digit = ""
for ch in s:
    if ch.isdigit():
        digit += ch
print(int(digit) if digit else 0)