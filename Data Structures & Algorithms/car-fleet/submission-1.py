class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        pairs = sorted(zip(position, speed), reverse = True)
        cars = []
        for p,s in pairs:
            time = (target - p) / s
            if not cars or time > cars[-1]:
                cars.append(time)
        return len(cars)
            
        



