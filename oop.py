class Cars:
    '''for object cars'''
    def __init__ (self,four_wheels,steering,side_mirror, dash_board,wind_screen,breaks):
        self.four_wheels = four_wheels
        self.steering = steering
        self.side_mirror = side_mirror
        self.dash_board = dash_board
        self.wind_screen = wind_screen
        self.breaks = breaks
    def move (self,speed): 
        return f"The car is moving {speed} Km/hr"
    def carry_load (self):
        return "The car can carry load"
    def use_fuel (self):
        return "The car uses fuel"
    def stop (self,nurse):
        return f"The car stops {nurse}"
    
Car1 = Cars(4, 1, 2, "blacks", "glass",2)
print(dir(Car1))
print(type(Car1))
print(Car1.four_wheels)
print(Car1.move(50))
print(Car1.stop(34))