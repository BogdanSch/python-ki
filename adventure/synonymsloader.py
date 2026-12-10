def load_synonyms(path: str = "data/Synonyms.dat") -> dict[str, str]:
    synonyms: dict[str, str] = dict()
    with open(path) as f:
        for line in f.readlines():
            data = line.split("=")
            synonyms[data[0].strip()] = data[1].strip()
            
    return synonyms