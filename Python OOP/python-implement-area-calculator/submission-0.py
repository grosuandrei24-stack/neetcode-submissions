import math
from math import pi

class AreaCalc:
    # TODO: Implement calculate method
    def calculate(self, *args) -> float:
        if len(args) > 1:
            return args[0] * args[1]
        return round(pi*(args[0]**2),2)
    

    
# Don't modify the following code
calc = AreaCalc()
print(calc.calculate(5))    
print(calc.calculate(4, 6))
