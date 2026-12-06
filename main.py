from pathlib import Path

ENTRY = "Everyone called me 'the polite slice,' then left me here to grow old beside a grease stain shaped exactly like betrayal."

output_path = Path("/output/entry.txt")
output_path.parent.mkdir(parents=True, exist_ok=True)
output_path.write_text(ENTRY + "\n", encoding="utf-8")
