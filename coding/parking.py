"""
Parking Lot

Cars come to park in your parking lot. 
Facilitate a parking system that assigns parking spots to a car upon entry.
When a car leaves, the parking spot is made available once again.

Clarifying Questions:
Do parking spots have a size? Small, Medium, Large
Is ther only one entrance? Yes
Does distance to entrance matter? No at first

Core Entities:
Car
Parking Spot
Parking Lot
"""

enum Size:
    SMALL,
    MEDIUM,
    LARGE


class ParkingSpot:
    - size: Size
    - taken: bool
    - id: int

    + isTaken() -> bool
    + takeSpot() -> bool
    + getSize() -> Size
    + fits(Size) -> bool



class ParkingLot:
    - parkingSpots: ParkingSpot[]

    + findSpot(Size) -> ParkingSpot
    + exitSpot(ParkingSpot)


    def findSpot(self, size: Size):
        for p in self.ParkingSpot:
            if not p.isTaken() and p.fits(size):
                p.takeSpot()
                return p
        return None
        
