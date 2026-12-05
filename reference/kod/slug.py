import re
def tr_slug(s):
    t = str.maketrans('çğıİöşüÇĞIÖŞÜ', 'cgiiosucgiosu')
    s = s.translate(t).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')
