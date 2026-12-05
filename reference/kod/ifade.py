def evaluate(s: str) -> int:
    s = s.replace(' ', ''); i = 0
    def expr():
        nonlocal i
        v = term()
        while i < len(s) and s[i] in '+-':
            op = s[i]; i += 1; r = term(); v = v + r if op == '+' else v - r
        return v
    def term():
        nonlocal i
        v = factor()
        while i < len(s) and s[i] in '*/':
            op = s[i]; i += 1; r = factor()
            v = v * r if op == '*' else (abs(v) // abs(r)) * (1 if (v >= 0) == (r > 0) else -1)
        return v
    def factor():
        nonlocal i
        if s[i] == '-':
            i += 1; return -factor()
        if s[i] == '(':
            i += 1; v = expr(); i += 1; return v
        j = i
        while i < len(s) and s[i].isdigit():
            i += 1
        return int(s[j:i])
    return expr()
