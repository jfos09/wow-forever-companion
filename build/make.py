import os;ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
h=open(ROOT+'/build/app.html').read();d=open(ROOT+'/build/data.json').read()
open(ROOT+'/index.html','w').write(h.replace('/*DATA*/null',d.replace('</','<\\/')))
