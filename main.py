import os

LINE = "$49,184 next Friday: crowded shorts after -46% YTD capitulation get squeezed if spot ETF inflows stay positive above $48,300."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
