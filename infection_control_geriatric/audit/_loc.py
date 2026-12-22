# usage: python3 audit/_loc.py Qnn [extra keys...] -> comma list of all keys in locators_Qnn.py plus extras
import re,sys,os
h=os.path.dirname(os.path.abspath(__file__))
p=f'{h}/../locators_{sys.argv[1]}.py'
k=re.findall(r"^ '(\w+)': \('\w+', ",open(p).read(),re.M) if os.path.exists(p) else []
print(', '.join(k+sys.argv[2:]))
