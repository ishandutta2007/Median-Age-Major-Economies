import matplotlib.pyplot as plt
import pandas as pd
OUTPUT_FILE = "assets/median_age_bump_chart_2026_2040_2060.png"

# Hardcoded data: (Economy, 2026, 2040, 2060)
data = [
    ("Philippines", 26.0, 29.5, 34.5),
    ("Israel", 30.0, 32.0, 34.8),
    ("Bangladesh", 30.0, 34.2, 40.2),
    ("India", 30.1, 34.4, 40.6),
    ("Mexico", 31.0, 35.5, 41.9),
    ("Indonesia", 31.8, 35.2, 40.0),
    ("Malaysia", 32.0, 36.3, 42.5),
    ("Saudi Arabia", 32.8, 36.6, 42.0),
    ("Argentina", 33.0, 36.2, 40.8),
    ("Vietnam", 33.0, 37.2, 43.2),
    ("Colombia", 33.0, 37.8, 44.6),
    ("Turkey", 34.4, 38.7, 44.9),
    ("Brazil", 35.4, 40.2, 47.0),
    ("UAE", 36.0, 39.5, 44.5),
    ("Australia", 38.5, 40.7, 43.9),
    ("Singapore", 39.0, 43.9, 50.9),
    ("United States", 39.5, 41.7, 44.9),
    ("Ireland", 40.0, 43.4, 48.2),
    ("China", 40.8, 46.7, 55.1),
    ("United Kingdom", 40.9, 43.1, 46.3),
    ("Sweden", 41.0, 43.0, 45.8),
    ("Norway", 41.0, 43.4, 46.8),
    ("Belgium", 42.0, 44.1, 47.1),
    ("Thailand", 42.0, 47.0, 54.2),
    ("Denmark", 42.0, 43.8, 46.4),
    ("Netherlands", 42.2, 44.4, 47.6),
    ("Russia", 42.3, 44.8, 48.4),
    ("France", 42.7, 44.8, 47.8),
    ("Canada", 42.8, 45.3, 48.9),
    ("Poland", 43.4, 47.2, 52.6),
    ("Switzerland", 44.0, 46.7, 50.5),
    ("Taiwan", 45.0, 50.3, 57.9),
    ("Austria", 45.0, 47.7, 51.5),
    ("Romania", 46.0, 49.1, 53.5),
    ("Germany", 46.9, 48.7, 51.3),
    ("South Korea", 47.0, 53.0, 61.6),
    ("Hong Kong", 47.0, 51.5, 57.9),
    ("Spain", 47.2, 50.7, 55.7),
    ("Italy", 48.8, 51.9, 56.3),
    ("Japan", 50.2, 52.6, 56.0),
]

df = pd.DataFrame(data, columns=["Economy", "2026", "2040", "2060"])
years = ["2026", "2040", "2060"]

# Calculate ranks (1 = Youngest, 40 = Oldest)
ranks = pd.DataFrame()
ranks["Economy"] = df["Economy"]
for y in years:
    ranks[y] = df[y].rank(ascending=True, method="first")

# Highlight key movers to keep the 40-line chart readable
highlights = {
    "Philippines": "#bcbd22",   # Olive (Stays #1 youngest)
    "Israel": "#17becf",        # Cyan (Rises to #2 youngest)
    "Indonesia": "#2ca02c",     # Green (Moves into top 3 youngest)
    "India": "#e377c2",         # Pink
    "United States": "#1f77b4", # Blue (Moves up in youth rank due to slower aging)
    "China": "#ff7f0e",         # Orange (Drops sharply toward oldest)
    "Thailand": "#9467bd",      # Purple (Drops sharply toward oldest)
    "South Korea": "#d62728",   # Red (Drops to #40 oldest)
    "Japan": "#8c564b",         # Brown (Starts #40, moves up slightly to #37)
}

fig, ax = plt.subplots(figsize=(13, 15))

for idx, row in ranks.iterrows():
    econ = row["Economy"]
    y_vals = [row["2026"], row["2040"], row["2060"]]
    
    if econ in highlights:
        color = highlights[econ]
        lw = 2.8
        alpha = 0.95
        zorder = 3
        fontweight = "bold"
    else:
        color = "#cccccc"
        lw = 1.2
        alpha = 0.6
        zorder = 1
        fontweight = "normal"
        
    ax.plot(years, y_vals, marker="o", markersize=6, color=color, linewidth=lw, alpha=alpha, zorder=zorder)
    
    # Left labels (2026)
    age_2026 = df.loc[idx, "2026"]
    ax.text(-0.04, y_vals[0], f"{int(y_vals[0])}. {econ} ({age_2026})", 
            ha="right", va="center", fontsize=8.5, color="black" if econ in highlights else "#555555", fontweight=fontweight)
            
    # Right labels (2060)
    age_2060 = df.loc[idx, "2060"]
    ax.text(2.04, y_vals[2], f"{int(y_vals[2])}. {econ} ({age_2060})", 
            ha="left", va="center", fontsize=8.5, color="black" if econ in highlights else "#555555", fontweight=fontweight)

# Formatting the bump chart
ax.invert_yaxis()  # Rank 1 (Youngest) at the top, Rank 40 (Oldest) at the bottom
ax.set_xlim(-0.55, 2.55)
ax.set_ylim(41, 0)
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(years, fontsize=13, fontweight="bold")
ax.xaxis.tick_top()

# Remove spines and y-axis ticks
ax.set_yticks([])
for spine in ["top", "bottom", "left", "right"]:
    ax.spines[spine].set_visible(False)

# Vertical gridlines for the three milestone years
ax.grid(axis="x", linestyle="--", alpha=0.5, color="#888888")

plt.title("Median Age Rank Bump Chart: Major Economies (2026 → 2040 → 2060)\n(Rank 1 = Youngest Economy, Rank 40 = Oldest Economy)", 
          fontsize=15, fontweight="bold", pad=25)

plt.tight_layout()
plt.show()

plt.savefig(OUTPUT_FILE, dpi=200, bbox_inches="tight")
plt.show()