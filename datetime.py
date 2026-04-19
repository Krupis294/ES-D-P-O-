#MicroPython datetime module for ESP32/ESP8266
class datetime:
    def __init__(self, year, month, day, hour=0, minute=0, second=0):
        self.year = year
        self.month = month
        self.day = day
        self.hour = hour
        self.minute = minute
        self.second = second

    @staticmethod
    def fromtimestamp(ts):
        import utime
        t = utime.localtime(ts)
        return datetime(t[0], t[1], t[2], t[3], t[4], t[5])

    @staticmethod
    def now():
        import utime
        t = utime.localtime()
        return datetime(t[0], t[1], t[2], t[3], t[4], t[5])

    def strftime(self, fmt):
        fmt = fmt.replace('%Y', '{:04d}'.format(self.year))
        fmt = fmt.replace('%m', '{:02d}'.format(self.month))
        fmt = fmt.replace('%d', '{:02d}'.format(self.day))
        fmt = fmt.replace('%H', '{:02d}'.format(self.hour))
        fmt = fmt.replace('%M', '{:02d}'.format(self.minute))
        fmt = fmt.replace('%S', '{:02d}'.format(self.second))
        return fmt

    def __str__(self):
        return '{:04d}-{:02d}-{:02d} {:02d}:{:02d}:{:02d}'.format(
            self.year, self.month, self.day,
            self.hour, self.minute, self.second
        )