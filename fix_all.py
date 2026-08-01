# -*- coding: utf-8 -*-
import re
import json
import os

# 1. Update index.html
with open('index.html', 'r') as f:
    html = f.read()

# Replace Unsplash images with local placeholder
html = re.sub(r'https://images\.unsplash\.com/[^\s"\'<>]+', 'assets/images/placeholder.svg', html)
# Also fix any ones we previously replaced with assets/images/img_X.jpg
html = re.sub(r'assets/images/img_\d+\.jpg', 'assets/images/placeholder.svg', html)

# Remove font-awesome link
html = re.sub(r'<link rel="stylesheet" href="https://cdnjs\.cloudflare\.com/ajax/libs/font-awesome/[^>]+>', '', html)
html = html.replace('<link rel="stylesheet" href="assets/css/all.min.css">', '') # in case we already modified it

# Replace font-awesome icons with emojis
replacements = {
    r'<i class="fa-solid fa-calendar-check"></i>': '📅',
    r'<i class="fa-solid fa-moon"></i>': '🌙',
    r'<i class="fa-solid fa-ticket"></i>': '🎟️',
    r'<i class="fa-solid fa-shield-halved"></i>': '🛡️',
    r'<i class="fa-solid fa-calendar-days"></i>': '🗓️',
    r'<i class="fa-solid fa-users"></i>': '👥',
    r'<i class="fab fa-facebook"></i>': '🔵',
    r'<i class="fab fa-instagram"></i>': '📸',
    r'<i class="fab fa-linkedin"></i>': '💼',
    r'<i class="fab fa-github"></i>': '🐙',
    r'<i class="fa-solid fa-arrow-up"></i>': '⬆️'
}
for old, new in replacements.items():
    html = html.replace(old, new)

with open('index.html', 'w') as f:
    f.write(html)

# 2. Update events.json
with open('events.json', 'r') as f:
    events = json.load(f)

for event in events:
    if 'unsplash.com' in event['image'] or 'assets/images/event_' in event['image']:
        event['image'] = 'assets/images/placeholder.svg'

with open('events.json', 'w') as f:
    json.dump(events, f, indent=4)

# 3. Create placeholder.svg
if not os.path.exists('assets/images'):
    os.makedirs('assets/images')

svg_content = '''<svg width="900" height="600" xmlns="http://www.w3.org/2000/svg">
  <rect width="100%" height="100%" fill="#cccccc"/>
  <text x="50%" y="50%" font-family="sans-serif" font-size="50" fill="#666666" text-anchor="middle" dominant-baseline="middle">Event Image</text>
</svg>'''

with open('assets/images/placeholder.svg', 'w') as f:
    f.write(svg_content)
    
# 4. Create favicon to fix 404
with open('favicon.ico', 'wb') as f:
    f.write(b"")

print("Fixed!")
