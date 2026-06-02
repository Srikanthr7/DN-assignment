import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

class Category:
    def __init__(self, name, limit):
        self.name = name
        self.limit = limit
        self.spent = 0

    def add_expense(self, amount):
        self.spent += amount
        if self.spent > self.limit:
            print(f"  ⚠  ALERT: Overspending in '{self.name}'! "
                  f"(spent ${self.spent:.2f} / limit ${self.limit:.2f})")

    @property
    def remaining(self):
        return max(self.limit - self.spent, 0)

    @property
    def over_budget(self):
        return self.spent > self.limit


budget = {
    "Food":          Category("Food",          300),
    "Rent":          Category("Rent",         1000),
    "Transport":     Category("Transport",     150),
    "Entertainment": Category("Entertainment", 100),
    "Utilities":     Category("Utilities",     200),
}

print("=" * 50)
print("        Monthly Budget Planner")
print("=" * 50)
print("Available categories:", ", ".join(budget.keys()))
print("Type 'done' to finish entering expenses.\n")

while True:
    cat_input = input("Enter category name (or 'done'): ").strip()
    if cat_input.lower() == "done":
        break

    
    matched = next((k for k in budget if k.lower() == cat_input.lower()), None)
    if matched is None:
        print(f"  Category '{cat_input}' not found. Try again.\n")
        continue

    try:
        amount = float(input(f"  Enter expense amount for {matched}: $"))
        if amount < 0:
            print("  Amount cannot be negative.\n")
            continue
        budget[matched].add_expense(amount)
        print(f"  Added ${amount:.2f} to {matched}.\n")
    except ValueError:
        print("  Invalid amount. Please enter a number.\n")


print("\n" + "=" * 50)
print("            Budget Summary")
print("=" * 50)
print(f"{'Category':<15} {'Spent':>8} {'Limit':>8} {'Status':>12}")
print("-" * 50)
for cat in budget.values():
    status = "OVER BUDGET" if cat.over_budget else "OK"
    print(f"{cat.name:<15} ${cat.spent:>7.2f} ${cat.limit:>7.2f} {status:>12}")
print("=" * 50)


names  = [c.name  for c in budget.values()]
spent  = [c.spent for c in budget.values()]
limits = [c.limit for c in budget.values()]


palette  = ["#4CAF50", "#2196F3", "#FF9800", "#9C27B0", "#00BCD4"]
colors   = ["#e74c3c" if budget[n].over_budget else palette[i % len(palette)]
            for i, n in enumerate(names)]

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Monthly Budget Planner", fontsize=16, fontweight="bold", y=1.01)


ax1 = axes[0]
spent_nonzero = [(s, n, c) for s, n, c in zip(spent, names, colors) if s > 0]

if spent_nonzero:
    s_vals, s_names, s_cols = zip(*spent_nonzero)
    wedges, texts, autotexts = ax1.pie(
        s_vals,
        labels=s_names,
        colors=s_cols,
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.82,
        wedgeprops=dict(edgecolor="white", linewidth=2),
    )
    for at in autotexts:
        at.set_fontsize(9)
    ax1.set_title("Spending Distribution", fontsize=13, fontweight="bold", pad=12)
else:
    ax1.text(0.5, 0.5, "No expenses\nentered yet",
             ha="center", va="center", fontsize=13, color="gray")
    ax1.set_title("Spending Distribution", fontsize=13, fontweight="bold", pad=12)
    ax1.axis("off")

ax2 = axes[1]
x = range(len(names))
bar_w = 0.35

bars_limit = ax2.bar([i - bar_w / 2 for i in x], limits, bar_w,
                     label="Limit", color="#B0BEC5", edgecolor="white", linewidth=1.5)
bars_spent = ax2.bar([i + bar_w / 2 for i in x], spent,  bar_w,
                     label="Spent", color=colors,  edgecolor="white", linewidth=1.5)

for bar in bars_spent:
    h = bar.get_height()
    if h > 0:
        ax2.text(bar.get_x() + bar.get_width() / 2, h + 5,
                 f"${h:.0f}", ha="center", va="bottom", fontsize=8)

ax2.set_xticks(list(x))
ax2.set_xticklabels(names, rotation=20, ha="right", fontsize=9)
ax2.set_ylabel("Amount ($)", fontsize=11)
ax2.set_title("Spent vs. Limit per Category", fontsize=13, fontweight="bold", pad=12)
ax2.legend(fontsize=10)
ax2.yaxis.grid(True, linestyle="--", alpha=0.6)
ax2.set_axisbelow(True)

over_patch = mpatches.Patch(color="#e74c3c", label="Over Budget")
ax2.legend(handles=[bars_limit, bars_spent[0], over_patch],
           labels=["Limit", "Spent", "Over Budget"], fontsize=9)

plt.tight_layout()
plt.savefig("budget_summary.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nChart saved as 'budget_summary.png'.")