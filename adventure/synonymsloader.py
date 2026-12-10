def load_synonyms(path: str = "data/Synonyms.dat"):
    synonyms: dict[str, str] = dict()
    with open(path) as f:
        for line in f.readlines():
            data = line.split("=")
            synonyms[data[0]] = data[1]
            
    return synonyms