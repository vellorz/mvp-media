"""one.py SHOT <j7_build args>: builds one J7 shot only (the other shots' sections of j7_build.py are cut), then writes the same files as split.py.
  python one.py S23 RIG KIT NOW VAULT SHOP WORDS KITMAP OUT.blend"""
import sys, os, re, faulthandler; faulthandler.enable()
S = sys.argv[1]; sys.argv = [sys.argv[0]] + sys.argv[2:]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
s = open(H + '/j7_build.py').read(); p = [s.index('# =============== %s:' % x) for x in ('S22', 'S23', 'S24')]; e = s.index('# ---------------- out')
sec = {'S22': s[p[0]:p[1]], 'S23': s[p[1]:p[2]], 'S24': s[p[2]:e]}
exec(compile(s[:p[0]] + sec[S] + s[e:], H + '/j7_build.py', 'exec'), {'__name__': '__main__', '__file__': H + '/j7_build.py'})
