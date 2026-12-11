import os

ENTRY = (
    "Restart required to install updates. Your 40 unsaved tabs, the 2 a.m. essay, "
    "and the client on Zoom in 3 minutes will all be exactly where you left them. "
    "Probably. Restart now?"
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
if not os.path.isabs(out_dir):
    out_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), out_dir)
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
