#!/usr/bin/env python3
import argparse
from urllib.parse import urlparse, urljoin, urldefrag
import requests
from html.parser import HTMLParser

class   LinkParser(HTMLParser):
        def __init__(self):
            super().__init__()
            self.links = []
            self.images = []

        def handle_starttag(self, tag, attrs):
            attrs = dict(attrs)

            if tag == 'a' and attrs.get('href'):
                self.links.append(attrs['href'])
            elif tag == 'iframe' and attrs.get('src'):
                self.links.append(attrs['src'])
            elif tag == 'img':
                if attrs.get('src'):
                    self.images.append(attrs['src'])
                if attrs.get('data-src'):
                    self.images.append(attrs['data-src'])
                if attrs.get('srcset'):
                    self.images.extend(parse_srcset(attrs['srcset']))
            elif tag == 'source' and attrs.get('srcset'):
                self.images.extend(parse_srcset(attrs['srcset']))


def parse_srcset(value):
    urls = []
    for item in value.split(','):
        item = item.strip()
        if item:
            urls.append(item.split()[0])
    return urls


def extract_links(html):
    parser = LinkParser()
    parser.feed(html)
    return parser.links, parser.images


def parse_args():
    parser = argparse.ArgumentParser(
        prog='Spider',
        description='extract all the images from a website recursively'
    )

    parser.add_argument('url')
    parser.add_argument('-r', action='store_true', help='download images recursively')
    parser.add_argument('-l', type=int, default=5, help='max depth level(default: 5)')
    parser.add_argument('-p', default='./data/', help='path to save images(default: ./data/)')

    args = parser.parse_args()
    return args


def fetch_url(url):
    try:
        res = requests.get(url)
        res.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Error ferching {url} : {e}")
        return None
    return res.text


def spider(url, depth, max_depth, domaine, visited, path):
    if depth > max_depth or url in visited:
        return
    visited.add(url)

    html = fetch_url(url)
    if html is None:
        return

    links, images = extract_links(html)
    print(links)
    print(images)
    # download_img(images, url, path)

    for href in links:
        full = urljoin(url, href)
        full, _ = urldefrag(full)
        parsed = urlparse(full)
        if parsed.scheme in ('http', 'https') and parsed.netloc == domaine:
            spider(full, depth + 1, max_depth, domaine, visited, path)

def main():
    args = parse_args()
    domaine = urlparse(args.url).netloc
    visited = set()
    spider(args.url, 0, args.l, domaine, visited, args.p)
    print(domaine)

if __name__ == '__main__':
    main()
