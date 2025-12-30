class House:
    def __init__(self,name,room,flor,city,color):
        self.name = name
        self.room = room
        self.flor = flor
        self.city = city
        self.color = color

    def Change_color(self, color):
        assert  color , "put color"
        self.color = color
        print(f"color of {self.name} has changed to ({self.color}) \n")


house1 = House("house1",5,2,"A","red")
print(house1.name,house1.room, house1.flor , house1.city , house1.color,"\n")

house1.Change_color("black")
print(house1.name,house1.room, house1.flor , house1.city , house1.color,"\n")


house2 = House("house2",79,3,"T","blue")
print(house2.name,house2.room, house2.flor , house2.city , house2.color,"\n")