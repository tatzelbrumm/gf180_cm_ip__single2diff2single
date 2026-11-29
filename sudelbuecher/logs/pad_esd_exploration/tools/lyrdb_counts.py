import sys, xml.etree.ElementTree as ET
from collections import Counter
for f in sys.argv[1:]:
    c = Counter(i.find('category').text.strip("'") for i in ET.parse(f).getroot().find('items'))
    print(f.split('/')[-1], sum(c.values()), dict(sorted(c.items())))
