d = {"sanju": 89, "kohli": 45, "dravid": 158, "azhar": 77}

print(d)

x = d.items()

for i, j in x:
    print(f"{i} scored {j} runs")

ans = d.values()
ans = set(ans)

f_max = max(ans)

for i, j in x:
    if j == f_max:
        print(f"{i} score max runs {j}")
        break