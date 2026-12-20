from pathlib import Path


ENTRY = (
    'Late Again writes boss-safe excuses in one tap: pick traffic, train, or alarm, '
    'then copy—“My alarm clock joined a union and won.” Download free.'
)


output_dir = Path('/output')
try:
    output_dir.mkdir(parents=True, exist_ok=True)
except PermissionError:
    # Keep local Windows verification usable; the harness provides /output.
    output_dir = Path.cwd() / 'output'
    output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / 'entry.txt').write_text(ENTRY, encoding='utf-8')
