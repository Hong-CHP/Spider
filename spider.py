#!/usr/bin/env python3

import argparse

parser = argparse.ArgumentParser(
    prog='Spider',
    description='extract all the images from a website recursively'
)

parser.add_argument('url')
parser.add_argument('-r', action='store_true', help='download images recursively')
parser.add_argument('-l', type=int, default=5, action='store_true', help='max depth level(default: 5)')
parser.add_argument('-p', default='./data/', action='store_true', help='path to save images(default: ./data/)')

