def load_synonyms(path: str = "data/Synonyms.dat"):
    synonyms = dict()
    with open(path) as f:
        for line in f.readlines():
            