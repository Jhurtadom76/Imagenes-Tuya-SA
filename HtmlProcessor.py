#!/usr/bin/env python3
import base64
from pathlib import Path
from html.parser import HTMLParser

class ImgParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
    
    def handle_starttag(self, tag, attrs):
        if tag == 'img':
            self.images.append(dict(attrs))

def process_html(html_path):
    html_path = Path(html_path)
    base_dir = html_path.parent
    
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    parser = ImgParser()
    parser.feed(content)
    
    replacements = {}
    mime_types = {
        '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
        '.png': 'image/png', '.gif': 'image/gif',
        '.webp': 'image/webp', '.svg': 'image/svg+xml',
        '.bmp': 'image/bmp'
    }
    
    for img in parser.images:
        src = img.get('src')
        if not src:
            continue
        
        img_path = Path(src)
        if not img_path.is_absolute():
            img_path = (base_dir / src).resolve()
        
        if not img_path.exists() or img_path.suffix.lower() not in {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp'}:
            continue
        
        with open(img_path, 'rb') as f:
            b64 = base64.b64encode(f.read()).decode('utf-8')
        
        mime = mime_types.get(img_path.suffix.lower(), 'application/octet-stream')
        replacements[src] = f'data:{mime};base64,{b64}'
    
    for orig, uri in replacements.items():
        content = content.replace(f'src="{orig}"', f'src="{uri}"')
        content = content.replace(f"src='{orig}'", f'src="{uri}"')
    
    output = html_path.parent / (html_path.stem + '_base64.html')
    with open(output, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    import sys
    for path in sys.argv[1:]:
        process_html(path)
