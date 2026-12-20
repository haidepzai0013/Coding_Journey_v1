print("\033[1m——— Count and Say ———\033[0m")
n = int(input("Nhap so thu: "))
print("")
s = '1'
s2 = ''
dem = 1
for i in range(n - 1):
    for j in range(1, len(s)):
        if s[j - 1] == s[j]:
            dem += 1
            continue
        else:
            s2 += str(dem)
            s2 += s[j - 1]
            dem = 1
    s2 += str(dem)
    s2 += s[len(s) - 1]
    dem = 1
    s = s2
    s2 = ''
print(f"\033[1m—— {s} ——\033[0m")