# Entry: a smoke detector's restaurant review.
import os

ENTRY = "Five stars for the toast: it arrived smoking, screaming, and personally offended me. The bacon was merely warm, but the ceiling show was unforgettable."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
