import matplotlib.pyplot as plt

months = []
profits = []

n = 12

for i in range(n):
    month = input("Enter month name: ")
    profit = int(input("Enter total profit: "))

    months.append(month)
    profits.append(profit)

plt.plot(months, profits, marker='o')

plt.xlabel("Month Number")
plt.ylabel("Total profit")
plt.title("Monthly Profit of Company ABC")

plt.show()