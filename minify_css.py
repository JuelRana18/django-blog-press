from pathlib import Path
import csscompressor

CSS_DIR = Path('static/css')

for css_file in CSS_DIR.glob('*.css'):
    if '.optimized' in css_file.stem:
        continue
    original = css_file.read_text(encoding='utf-8')
    minified = csscompressor.compress(original)
    output = css_file.with_name(f"{css_file.stem}.optimized.css")
    output.write_text(minified, encoding='utf-8')
    print(f"Minified: {css_file.name}")