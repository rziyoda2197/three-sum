def top_kombinatsiyalar(a, b, c):
    kombinatsiyalar = []
    for i in range(a + 1):
        for j in range(b + 1):
            k = a + b - i - j
            if i + j + k == 0:
                kombinatsiyalar.append((i, j, k))
    return kombinatsiyalar

a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))
c = int(input("Uchinchi sonni kiriting: "))

kombinatsiyalar = top_kombinatsiyalar(a, b, c)
for kombinatsiya in kombinatsiyalar:
    print(kombinatsiya)
```

```python
def top_kombinatsiyalar(a, b, c):
    kombinatsiyalar = []
    for i in range(a + 1):
        for j in range(b + 1):
            k = a + b - i - j
            if i + j + k == 0:
                kombinatsiyalar.append((i, j, k))
    return kombinatsiyalar

a = 10
b = 5
c = 5
kombinatsiyalar = top_kombinatsiyalar(a, b, c)
for kombinatsiya in kombinatsiyalar:
    print(kombinatsiya)
