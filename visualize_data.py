import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

df = pd.read_csv("toy_hr_data.csv")

fig = plt.figure(figsize=(14, 10))
fig.suptitle("HR Data Overview", fontsize=16, fontweight="bold", y=0.98)
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.45, wspace=0.35)

# 1. Headcount by department
ax1 = fig.add_subplot(gs[0, 0])
counts = df["department"].value_counts()
ax1.bar(counts.index, counts.values, color="steelblue")
ax1.set_title("Headcount by Department")
ax1.set_ylabel("Employees")
ax1.tick_params(axis="x", rotation=30)

# 2. Avg salary by department
ax2 = fig.add_subplot(gs[0, 1])
avg_sal = df.groupby("department")["salary"].mean().sort_values()
ax2.barh(avg_sal.index, avg_sal.values / 1000, color="darkorange")
ax2.set_title("Avg Salary by Department")
ax2.set_xlabel("Salary (k$)")

# 3. Salary distribution (histogram)
ax3 = fig.add_subplot(gs[0, 2])
ax3.hist(df["salary"] / 1000, bins=12, color="mediumseagreen", edgecolor="white")
ax3.set_title("Salary Distribution")
ax3.set_xlabel("Salary (k$)")
ax3.set_ylabel("Count")

# 4. Satisfaction score by department (box plot)
ax4 = fig.add_subplot(gs[1, 0])
depts = sorted(df["department"].unique())
ax4.boxplot(
    [df[df["department"] == d]["satisfaction_score"].values for d in depts],
    labels=depts,
    patch_artist=True,
    boxprops=dict(facecolor="lightcoral"),
)
ax4.set_title("Satisfaction by Department")
ax4.set_ylabel("Satisfaction Score")
ax4.tick_params(axis="x", rotation=30)

# 5. Tenure vs satisfaction scatter
ax5 = fig.add_subplot(gs[1, 1])
colors = {"Engineering": "steelblue", "Sales": "darkorange",
          "Marketing": "mediumseagreen", "HR": "lightcoral", "Finance": "purple"}
for dept, grp in df.groupby("department"):
    ax5.scatter(grp["tenure_years"], grp["satisfaction_score"],
                label=dept, color=colors.get(dept), alpha=0.7, s=40)
ax5.set_title("Tenure vs Satisfaction")
ax5.set_xlabel("Tenure (years)")
ax5.set_ylabel("Satisfaction Score")
ax5.legend(fontsize=7)

# 6. Performance rating distribution
ax6 = fig.add_subplot(gs[1, 2])
rating_counts = df["performance_rating"].value_counts().sort_index()
ax6.bar(rating_counts.index.astype(str), rating_counts.values, color="mediumpurple")
ax6.set_title("Performance Rating Distribution")
ax6.set_xlabel("Rating")
ax6.set_ylabel("Count")

plt.savefig("hr_data_viz.png", dpi=150, bbox_inches="tight")
print("Saved hr_data_viz.png")
