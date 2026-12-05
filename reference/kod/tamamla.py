class Autocomplete:
    def __init__(self):
        self.w = {}
    def add(self, word, weight=1):
        self.w[word] = self.w.get(word, 0) + weight
    def top(self, prefix, k):
        c = [x for x in self.w if x.startswith(prefix)]
        return sorted(c, key=lambda x: (-self.w[x], x))[:k]
