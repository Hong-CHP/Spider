#!/usr/bin/env python3
import argparse
from urllib.parse import urlparse
import requests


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


def spider(url, depth, max_depth, domaine, visited):
    if depth > max_depth or url in visited:
        return
    visited.add(url)

    html = fetch_url(url)
    if html is None:
        return

    download_img(html, url)

    for href in extract_links(html):
        


def main():
    args = parse_args()
    if not fetch_url(args.url):
        return
    domaine = urlparse(args.url).netloc
    visited = []
    spider(args.url, args.l, 10, domaine, visited)
    print(domaine)

if __name__ == '__main__':
    main()
