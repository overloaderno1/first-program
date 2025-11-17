class time:
    def __init__(self, h, m, s):
        self.h = h
        self.m = m
        self.s = s

    def is_valid(self):
        return (0 <= self.h < 24) and (0 <= self.m < 60) and (0 <= self.s < 60)
    def add_second(self):
        self.s += 1
        if self.s == 60:
            self.s = 0
            self.add_minute()
    def add_minute(self):
        self.m += 1
        if self.m == 60:
            self.m = 0
            self.add_hour()
    def add_hour(self):
        self.m += 1
        if self.h == 24:
            self.h = 0

    def show(self):
        return f"{self.h:02d}:{self.m:02d}:{self.s:02d}"
    
h, m, s = map(int, input('enter time (h m s) :').split())
t = time(h, m ,s)

if not t.is_valid():
    print("invalid time format!")
    exit()
sec = int(input("how many seconds to add? "))

for _ in range(sec):
    t.add_second()


print("new time =", t.show())