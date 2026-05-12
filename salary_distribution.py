import pandas as pd
import matplotlib.pyplot as plt
from fetch_data import fetch_data

records = fetch_data()
df = pd.DataFrame(records)
df["salary"] = df["salary"].astype(float)

mean_sal = df["salary"].mean()
median_sal = df["salary"].median()

fig, ax = plt.subplots(figsize=(9, 5))

ax.hist(df["salary"] / 1000, bins=15, color="steelblue", edgecolor="white", alpha=0.85)

ax.axvline(mean_sal / 1000, color="red", linewidth=2, label=f"Mean: ${mean_sal:,.0f}")
ax.axvline(median_sal / 1000, color="blue", linewidth=2, label=f"Median: ${median_sal:,.0f}")

ax.text(mean_sal / 1000 + 0.5, ax.get_ylim()[1] * 0.92,
        f"Mean\n${mean_sal:,.0f}", color="red", fontsize=9, va="top")
ax.text(median_sal / 1000 + 0.5, ax.get_ylim()[1] * 0.78,
        f"Median\n${median_sal:,.0f}", color="blue", fontsize=9, va="top")

ax.set_title("Salary Distribution", fontsize=14, fontweight="bold")
ax.set_xlabel("Salary (k$)")
ax.set_ylabel("Count")
ax.legend()

plt.tight_layout()
plt.savefig("salary_distribution.png", dpi=150, bbox_inches="tight")
print("Saved salary_distribution.png")
