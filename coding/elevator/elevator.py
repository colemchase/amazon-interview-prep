"""
Design an elevator system in a building. 
Users can request an elevtor, and chose a floor once inside.


Clarifying Questions:
Assume less than a dozen elevators
Assume less than 100 floors


Out of Scope:
Limit people in elevator


Core Entities:
People
Elevator
Elevator Controller
Floors
Requests
"""


class Elevator:
    - floor: int
    - requests: int[]

    def addRequest(self, floor: int):
        self.request.append(floor)


    def removeRequest(self, index):
        self.requests.pop(index)


    def getDest(self):
        if not self.request:
            return None

    def move(self):
        dest = self.getDest()

        if not dest:
            return

        if self.floor == dest:
            self.removeRequest(self.floor)
            return

        self.floor += 1 if self.floor < dest else -1
    


class ElevatorController:
    - elevators: Elevator[]
    - roundRobin: int

    def incrRoundRobin(self):
        self.roundRobin = self.roundRobin + 1 if self.roundRobin >= len(elevators) else 0


    def callElevator(self, floor: int):
        self.elevators[self.roundRobin].addRequest(floor)
        self.incrRoundRobin


    def move(self):
        for e in self.elevators:
            e.move()