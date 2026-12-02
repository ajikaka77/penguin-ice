import os

LINE = "Flew nine thousand miles to sell a penguin ice; he heard my whole pitch, bagged it himself, and sold it right back to me as artisanal Antarctic melt - I flew home with two bags and a loyalty card."

path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", os.path.dirname(os.path.abspath(__file__))), "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
