import ssl
import urllib2
import os
import json
import re

# Disable SSL verification for Python 2.7
try:
    ctx = ssl._create_unverified_context()
except AttributeError:
    ctx = None

def download(url, dest):
    print("Downloading {} to {}".format(url, dest))
    if not os.path.exists(os.path.dirname(dest)):
        os.makedirs(os.path.dirname(dest))
    try:
        req = urllib2.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        if ctx:
            response = urllib2.urlopen(req, context=ctx)
        else:
            response = urllib2.urlopen(req)
        with open(dest, 'wb') as out_file:
            data = response.read()
            out_file.write(data)
    except Exception as e:
        print("Failed to download {}: {}".format(url, e))

# 1. Download FontAwesome CSS and fonts
download("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css", "assets/css/all.min.css")
fonts = [
    "fa-solid-900.woff2",
    "fa-solid-900.ttf",
    "fa-brands-400.woff2",
    "fa-brands-400.ttf",
    "fa-regular-400.woff2",
    "fa-regular-400.ttf",
    "fa-v4compat.woff2",
    "fa-v4compat.ttf"
]
for font in fonts:
    download("https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/webfonts/{}".format(font), "assets/webfonts/{}".format(font))

# 2. Update index.html
with open('index.html', 'r') as f:
    html = f.read()

html = html.replace('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css', 'assets/css/all.min.css')

# Find and download all Unsplash images in index.html
unsplash_urls = set(re.findall(r'https://images\.unsplash\.com/[^\s"\'<>]+', html))
for i, url in enumerate(unsplash_urls):
    dest = "assets/images/img_{}.jpg".format(i)
    download(url, dest)
    html = html.replace(url, dest)

with open('index.html', 'w') as f:
    f.write(html)

# 3. Update events.json
with open('events.json', 'r') as f:
    events = json.load(f)

for i, event in enumerate(events):
    if 'unsplash.com' in event['image']:
        dest = "assets/images/event_{}.jpg".format(i)
        download(event['image'], dest)
        event['image'] = dest

with open('events.json', 'w') as f:
    json.dump(events, f, indent=4)

# 4. Create dummy favicon
with open('favicon.ico', 'wb') as f:
    f.write(b"")

print("Done!")
