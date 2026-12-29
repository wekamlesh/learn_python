from dataclasses import dataclass


@dataclass(frozen=True)
class Parcel:
    grams: int


print(Parcel(250))
