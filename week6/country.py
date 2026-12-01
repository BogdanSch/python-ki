class Country:
    def __init__(self, name: str, population: int, area: int) -> None:
        self.name = name
        self.population = population
        self.area = area
        
    def is_larger(self, other: 'Country') -> bool:
        """
        >>> canada = Country('Canada', 34482779, 9984670)
        >>> usa = Country('United States of America', 313914040, 9826675)
        >>> canada.is_larger(usa)
        True
        >>> uk = Country('United Kingdom', 69_483_939, 244_376)
        >>> uk.is_larger(canada)
        False
        """
        return self.area > other.area
        
    def population_density(self) -> float:
        """
        >>> c = Country('Land C', 100, 1000)
        >>> c.population_density()
        0.1
        >>> a = Country('Land A', 50000, 50000)
        >>> a.population_density()
        1.0
        """
        return self.population / self.area
        
    def __str__(self) -> str:
        """
        >>> canada = Country('Canada', 34482779, 9984670)
        >>> print(canada)
        {self.name} has a population of {self.population} and is {self.area} square km.
        """
        return f"{self.name} has a population of {self.population} and is {self.area} square km."

if __name__ == '__main__':
    # stap 1
    # per land: naam, aantal mensen, opp. in vierkante kilometers
    canada = Country('Canada', 34482779, 9984670)
    print(canada.name)
    print(canada.population)
    print(canada.area)

    # stap 2
    usa = Country('United States of America', 313914040, 9826675)
    print(canada.is_larger(usa)) # geeft True

    # stap 3
    # bevolkingsdichtheid <- mensen per vierkante kilometer
    print(canada.population_density())

    # stap 4
    # definieer de __str__ method
    usa = Country('United States of America', 313914040, 9826675)
    print(usa)