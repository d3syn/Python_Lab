class Time:
    def __init__(self, hour, minute, second):
        self.__hour = hour
        self.__minute = minute
        self.__second = second

    def total_seconds(self):
        return self.__hour * 3600 + self.__minute * 60 + self.__second

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        total = self.total_seconds() + other.total_seconds()
        hour, remaining = divmod(total, 3600)
        minute, second = divmod(remaining, 60)
        return Time(hour, minute, second)

    def __str__(self):
        return f"{self.__hour:02d}:{self.__minute:02d}:{self.__second:02d}"


def read_time(number):
    print(f"Enter Time {number}:")
    hour = int(input("Hour: "))
    minute = int(input("Minute: "))
    second = int(input("Second: "))
    return Time(hour, minute, second)


time1 = read_time(1)
time2 = read_time(2)

sum_time = time1 + time2
print("Sum of the two times:", sum_time)
