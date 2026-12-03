class RGB:

    def __init__(self, red: int, green: int, blue: int) -> None:
        self._red = self._get_valid_color_code(red)
        self._green = self._get_valid_color_code(green)
        self._blue = self._get_valid_color_code(blue)

    @staticmethod
    def _get_valid_color_code(value: int) -> int:
        if value > 255:
            return 255
        elif value < 0:
            return 0
        return value

    def lighter(self, factor: float) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200).lighter(0.2)
        >>> c._red
        131
        >>> c._green
        171
        >>> c._blue
        211
    
        >>> c = RGB(250, 250, 250).lighter(0.5)
        >>> c._red
        252
        >>> c._green
        252
        >>> c._blue
        252
        """
        new_red = self._get_valid_color_code(round(self._red + factor * (255 - self._red)))
        new_green = self._get_valid_color_code(round(self._green + factor * (255 - self._green)))
        new_blue = self._get_valid_color_code(round(self._blue + factor * (255 - self._blue)))

        return RGB(new_red, new_green, new_blue)

    def darker(self, factor: float) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200).darker(0.3)
        >>> c._red
        70
        >>> c._green
        105
        >>> c._blue
        140
        >>> c = RGB(10, 20, 30).darker(0.5)
        >>> c._red
        5
        >>> c._green
        10
        >>> c._blue
        15
        """
        new_red = self._get_valid_color_code(round(self._red * (1 - factor)))
        new_green = self._get_valid_color_code(round(self._green * (1 - factor)))
        new_blue = self._get_valid_color_code(round(self._blue * (1 - factor)))

        return RGB(new_red, new_green, new_blue)

    def invert(self) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200).invert()
        >>> c._red
        155
        >>> c._green
        105
        >>> c._blue
        55
        >>> c = RGB(0, 0, 0).invert()
        >>> c._red
        255
        >>> c._green
        255
        >>> c._blue
        255
        """
        return RGB(
            255 - self._red,
            255 - self._green,
            255 - self._blue
        )

    def to_hex(self) -> str:
        """
        >>> RGB(100, 150, 200).to_hex()
        '#6496c8'
        >>> RGB(0, 15, 255).to_hex()
        '#000fff'
        """
        hex_red = hex(self._red)[2:]
        hex_green = hex(self._green)[2:]
        hex_blue = hex(self._blue)[2:]

        return f"#{hex_red}{hex_green}{hex_blue}"
        
    def __str__(self) -> str:
        return f"RGB({self._red}, {self._green}, {self._blue})"
        
if __name__ == '__main__':
    c = RGB(100, 150, 200)
    print(c)

    print(c.lighter(0.2))   # iets lichtere kleur
    print(c.darker(0.3))    # iets donkerdere kleur
    print(c.invert())       # omgekeerde kleur
    print(c.to_hex())       # geeft een CSS-kleur, bijvoorbeeld '#6496c8'