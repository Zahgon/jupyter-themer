from __future__ import print_function

import argparse
import glob
import notebook
import os
import sys


current_dir = os.path.dirname(os.path.realpath(__file__))
notebook_dir = os.path.dirname(notebook.__file__)
custom_css_filepath = notebook_dir + '/static/custom/custom.css'


def write_to_css(content, css_path):
    raise NotImplementedError


def run(args=None):
    raise NotImplementedError


if __name__ == '__main__':
    run()
