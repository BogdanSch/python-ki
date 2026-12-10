def load_synonyms(path: str = "data/Synonyms.dat"):
    with open(path) as f:
        for line in f.readlines():
            