import sys, glob, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import base
for g in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'g*.py'))): exec(open(g, encoding='utf-8').read().replace('from base import *', 'from base import *'), {})
base.report()
