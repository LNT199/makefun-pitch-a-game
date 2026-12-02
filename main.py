import os

ENTRY = "UNDERSTUDY: Baron Vex is sick. Tonight you play him. Nail his laugh, his 3 a.m. monologue, the line that makes the hero beg you to stay."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
