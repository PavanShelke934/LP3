n = int(input("Enter number of items: "))

profit = []
weight = []

for i in range(n):
    p = int(input("Enter profit: "))
    w = int(input("Enter weight: "))
    profit.append(p)
    weight.append(w)

capacity = int(input("Enter knapsack capacity: "))

# Calculate profit/weight ratio
ratio = []
for i in range(n):
    ratio.append(profit[i] / weight[i])

# Sort according to ratio in descending order
for i in range(n):
    for j in range(i + 1, n):
        if ratio[i] < ratio[j]:
            ratio[i], ratio[j] = ratio[j], ratio[i]
            profit[i], profit[j] = profit[j], profit[i]
            weight[i], weight[j] = weight[j], weight[i]

total_profit = 0

# Select items greedily
for i in range(n):
    if weight[i] <= capacity:
        total_profit += profit[i]
        capacity -= weight[i]
    else:
        total_profit += ratio[i] * capacity
        break

print("Maximum profit:", total_profit)
