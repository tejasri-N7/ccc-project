class FoodItem:
    def __init__(self, name, cost, satisfaction):
        self.name = name
        self.cost = cost
        self.satisfaction = satisfaction


def greedy_optimizer(items, budget):
    items = sorted(
        items,
        key=lambda x: x.satisfaction / x.cost if x.cost != 0 else 0,
        reverse=True
    )

    selected = []
    total_cost = 0
    total_satisfaction = 0

    for item in items:
        if total_cost + item.cost <= budget:
            selected.append(item)
            total_cost += item.cost
            total_satisfaction += item.satisfaction

    return selected, total_cost, total_satisfaction


def dp_optimizer(items, budget):
    n = len(items)
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            if items[i - 1].cost <= w:
                dp[i][w] = max(
                    items[i - 1].satisfaction + dp[i - 1][w - items[i - 1].cost],
                    dp[i - 1][w]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    selected = []
    w = budget

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(items[i - 1])
            w -= items[i - 1].cost

    selected.reverse()

    total_cost = sum(item.cost for item in selected)

    return selected, total_cost, dp[n][budget]


food_items = []
n = int(input("Enter number of food items: "))

for i in range(n):
    name = input(f"Enter name of item {i+1}: ")
    cost = int(input(f"Enter cost of {name}: "))
    satisfaction = int(input(f"Enter satisfaction of {name}: "))
    food_items.append(FoodItem(name, cost, satisfaction))

budget = int(input("Enter your total budget: "))


greedy_result, greedy_cost, greedy_score = greedy_optimizer(food_items, budget)

print("\nGREEDY RESULT")
for item in greedy_result:
    print(item.name, item.cost, item.satisfaction)
print("Total Cost:", greedy_cost)
print("Total Satisfaction:", greedy_score)


dp_result, dp_cost, dp_score = dp_optimizer(food_items, budget)

print("\nDP RESULT")
for item in dp_result:
    print(item.name, item.cost, item.satisfaction)
print("Total Cost:", dp_cost)
print("Total Satisfaction:", dp_score)