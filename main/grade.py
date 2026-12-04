from enum import IntEnum

class Grade(IntEnum):
    A = 4
    B = 3
    C = 2
    D_OR_F = 1

    def __str__(self):
        return "D/F" if self == Grade.D_OR_F else self.name