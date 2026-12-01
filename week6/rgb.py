class RGB:
    def __init__(self, red: int, green: int, blue: int) -> None:
        self._red = red
        self._green = green
        self._blue = blue
        
    def _get_valid_color_code(self, value: int) -> int:
        if value > 255:
            self._red = 255
        elif new_red < 0:
            self._red = 0
        else:
            self._red = new_value
        
    def set_red(self, value: int) -> None:
        new_value = self._red + value
        if new_value > 255:
            self._red = 255
        elif new_red < 0:
            self._red = 0
        else:
            self._red = new_value
    
    def set_green(self, value: int) -> None:
        new_value = self._green + value
        if new_value > 255:
            self._green = 255
        elif new_red < 0:
            self._green = 0
        else:
            self._green = new_value
    
    def set_blue(self, value: int) -> None:
        new_value = self._blue + value
        if new_value > 255:
            self._blue = 255
        elif new_red < 0:
            self._blue = 0
        else:
            self._blue = new_value
        
    def lighter(self, factor: float) -> 'RGB':
        """
        >>> c = RGB(100, 150, 200)
        >>> c.lighter(0.2)
        """
        value = factor * 255
        new_red = self._red + value
        if new_red > 255:
            new_red = 255
        new_green = self._green + value
        new_blue = self._blue + value
        return RGB(new_red, new_green, new_blue)
    
    def darker(self, factor: float) -> 'RGB':
        value = factor * 255
        return RGB(self._red - value, self._green - value, self._blue - value)
    
    def invert(self) -> 'RGB':
        return RGB(255 - self._red, 255 - self._green, 255 - self._blue)
        
    def to_hex(self) -> str:
        hex_red = hex(self._red)[1:]
        hex_green = hex(self._green)[1:]
        hex_blue = hex(self._blue)[1:]
        
        return f"#{hex_red}{hex_green}{hex_blue}"

if __name__ == '__main__':
    c = RGB(100, 150, 200)
    print(c)

    print(c.lighter(0.2))   # iets lichtere kleur
    print(c.darker(0.3))    # iets donkerdere kleur
    print(c.invert())       # omgekeerde kleur
    print(c.to_hex())       # geeft een CSS-kleur, bijvoorbeeld '#6496c8'