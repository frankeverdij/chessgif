#!/usr/bin/env python3

import argparse
import sys
from os import path
from chess_gif.gif_maker import GIFMaker

def main():
    parser = argparse.ArgumentParser(
        description = 'generates an animated GIF of a chess game from a PGN file',
        formatter_class = argparse.ArgumentDefaultsHelpFormatter)
    parser.add_argument('PGNfile', type = str,
        help = 'Portable Game Notation file')
    args = parser.parse_args(sys.argv[1:])

    GIFfile = path.splitext(args.PGNfile)[0] + '.gif' 
    obj = GIFMaker(delay=1000, h_margin = 10 , v_margin = 40, font = "LiberationSans-Bold.ttf", fontsize = 24)
    obj.make_gif_from_pgn_file(args.PGNfile, GIFfile)

if __name__ == "__main__":
    main()
