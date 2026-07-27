#!/usr/bin/env python3
import os
from pathlib import Path
import base64

def create_images():
    for d in ['images', 'blog-images', 'avatars']:
        Path(d).mkdir(exist_ok=True)
    
    png = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==')
    jpeg = base64.b64decode('/9j/4AAQSkZJRgABAQEAYABgAAD/2wBDAAEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/2wBDAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQEBAQH/wAARCAABAAEDASIAAhEBAxEB/8QAFQABAQAAAAAAAAAAAAAAAAAAAAv/xAAUEAEAAAAAAAAAAAAAAAAAAAAA/8VAFQEBAQAAAAAAAAAAAAAAAAAAAAX/xAAUEQEAAAAAAAAAAAAAAAAAAAAA/9oADAMBAAIRAxEAPwCwAA8A/9k=')
    
    for f in ['feature1.png', 'feature2.png', 'feature3.png']:
        with open(f'images/{f}', 'wb') as file:
            file.write(png)
    
    for f in ['hero-banner.jpg', 'gallery1.jpg', 'gallery2.jpg', 'gallery3.jpg']:
        with open(f'images/{f}', 'wb') as file:
            file.write(jpeg)
    
    for f in ['html5-css3.jpg', 'base64-encoding.jpg', 'python-automation.jpg']:
        with open(f'blog-images/{f}', 'wb') as file:
            file.write(jpeg)
    
    for f in ['code-example.png', 'base64-diagram.png', 'python-code.png']:
        with open(f'blog-images/{f}', 'wb') as file:
            file.write(png)
    
    for f in ['juan.jpg', 'maria.jpg', 'carlos.jpg']:
        with open(f'avatars/{f}', 'wb') as file:
            file.write(jpeg)
    
    with open('logo.svg', 'w') as f:
        f.write('<svg width="200" height="200" xmlns="http://www.w3.org/2000/svg"><rect width="200" height="200" fill="#667eea" rx="10"/><circle cx="100" cy="100" r="80" fill="#3498db"/></svg>')

if __name__ == '__main__':
    create_images()
