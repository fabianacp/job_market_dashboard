import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/bls_unemployment.csv")
df["Date"] = pd.to_datetime(
    df["Year"].astype(str) + "-" + df["Period"].str[1:],
    format="%Y-%m"
)

fig, ax = plt.subplots(figsize=(14, 6))

colors = {
    "Official_Unemployment_U3":    "#C0392B",
    "Real_Underemployment_U6":     "#E67E22",
    "Labor_Force_Participation":   "#1A1F3A"
}

for indicator, group in df.groupby("Indicator"):
    group = group.dropna(subset=["Value"])
    group = group.sort_values("Date")
    ax.plot(group["Date"], group["Value"],
        label=indicator.replace("_", " "),
        color=colors[indicator],
        linewidth=2.5,
        marker='o',
        markersize=2)
ax.set_title("The Real State of the US Labor Market (2020–2026)",
             fontsize=13, fontweight="bold")
ax.set_ylabel("% of Labor Force")
ax.legend(fontsize=9)
ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig("data/bls_trends.png", dpi=150, bbox_inches="tight")
plt.show()
print("✅ Chart saved!")