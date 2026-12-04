class Time:
    def __init__(self, text_time: str) -> None:
        time_components = text_time.split(":")
        self.hours = int(time_components[0])
        self.minutes = int(time_components[1])
        self.seconds = int(time_components[2])
    
    def to_seconds(self) -> int:
        """
        >>> Time("01:01:01").to_seconds()
        3661
        >>> Time("00:00:30").to_seconds()
        30
        >>> Time("23:59:59").to_seconds()
        86399
        """
        return self.hours * 3600 + self.minutes * 60 + self.seconds
        
    def next_hour(self) -> 'Time':
        """
        >>> str(Time("10:31:00").next_hour())
        '11:00:00'
        >>> str(Time("23:15:42").next_hour())
        '00:00:00'
        >>> str(Time("00:00:00").next_hour())
        '01:00:00'
        """
        new_hours = (self.hours + 1) % 24
        text_time = f"{new_hours}:0:0"
        return Time(text_time)
        
    def prev_minute(self) -> 'Time':
        """
        >>> str(Time("10:31:00").prev_minute())
        '10:30:00'
        >>> str(Time("10:00:00").prev_minute())
        '09:59:00'
        >>> str(Time("00:00:00").prev_minute())
        '23:59:00'
        """
        current_hour = self.hours
        prev_minutes = self.minutes - 1
        if prev_minutes < 0:
            current_hour = (current_hour - 1) % 24
            prev_minutes = 60 + prev_minutes
        
        text_time = f"{current_hour}:{prev_minutes}:{self.seconds}"
        return Time(text_time)
        
    def __add__(self, other: int) -> 'Time':
        """
        >>> str(Time("10:31:00") + 90)
        '10:32:30'
        >>> str(Time("23:59:30") + 60)
        '00:00:30'
        >>> str(Time("00:00:00") + 3600)
        '01:00:00'
        """
        new_seconds = (self.to_seconds() + other) % (24 * 3600)
        
        new_hours = new_seconds // 3600
        new_seconds -= new_hours * 3600
        
        new_minutes = new_seconds // 60
        new_seconds -= new_minutes * 60
        
        text_time = f"{new_hours}:{new_minutes}:{new_seconds}"
        return Time(text_time)
        
    def __sub__(self, other: int) -> 'Time':
        """
        >>> str(Time("10:31:00") - 45)
        '10:30:15'
        >>> str(Time("00:00:30") - 60)
        '23:59:30'
        >>> str(Time("12:00:00") - 3600)
        '11:00:00'
        """
        new_seconds = (self.to_seconds() - other) % (24 * 3600)
        
        new_hours = new_seconds // 3600
        new_seconds -= new_hours * 3600
        
        new_minutes = new_seconds // 60
        new_seconds -= new_minutes * 60
        
        text_time = f"{new_hours}:{new_minutes}:{new_seconds}"
        return Time(text_time)
        
    def __str__(self) -> str:
        """
        >>> str(Time("10:31:00"))
        '10:31:00'
        >>> str(Time("01:02:03"))
        '01:02:03'
        >>> str(Time("23:59:59"))
        '23:59:59'
        """
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

if __name__ == '__main__':
    t = Time("10:31:00")
    print(t + 90)          # 90 seconden later
    print(t - 45)          # 45 seconden eerder
    print(t.next_hour())   # 11:00:00
    print(t.prev_minute()) # 10:30:00
    print(t)               # nog steeds 10:31:00