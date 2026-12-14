class Point:
    counter = 0
    def __init__(self, x=0, y=0):
        Point.counter = Point.counter + 1
        self.__id = Point.counter
        self.__x = x
        self.__y = y
        
    def print(self):
        print('Point')
        print(self.__id , self.__x, self.__y)
    
    def getX(self):
        return self.__x
    
    def getY(self):
        return self.__y
    
    def setX(self, x):
        self.__x = x
        
    def setY(self, y):
        self.__y = y
        
    @property
    def x(self):
        return self.__x
    
    @property
    def y(self):
        return self.__y
    
    @x.setter
    def x(self, x):
        self.__x = x
        
          
#Algorithms
class Algorithms:
    
    def distance(p1, p2):
        dx = p1.x - p2.x
        dy = p1.y - p2.y
        
        return (dx*dx + dy*dy)**0.5
    
    def distance2(self, p1, p2):
        dx = p1.x - p2.x
        dy = p1.y - p2.y
        
        return (dx*dx + dy*dy)**0.5
    
    def length(self, l):
        return self.distance2(l.s, l.e)
    
class Line:
    def __init__(self, s, e):
        self.__s = s
        self.__e = e
        
    def print(self):
        print('Line:')
        self.__s.print()
        self.__e.print()
        
    @property
    def s(self):
        return self.__s
    
    @property
    def e(self):
        return self.__e
        
    @s.setter
    def s(self, s):
            self.__s = s

    @e.setter
    def e(self, e):
            self.__e = e
            
class PolyLine:
    def __init__(self, *points):
        self.__vertices = points
        
    def print(self):
        print('PolylineG')
        for p in pol:
            p.print()
        
class GO:
    def __init__(self, line, color):
        self.__line = line
        self.__color = color
        
    def print(self):
        print('Attributes')
        print(self.__color)
        print(self.__line)
        
        
class PointG(GO, Point):
    def __init__ (self, color, line, x, y):
        GO.__init__(self, line, color)
        Point.__init__(self, x, y)
        pass
    
    def print(self):
        print('PointG')
        GO.print(self)
        Point.print(self)
    
    
class PolyLineG(GO, Point):
    def __init__(self, color,line, *points):
        GO.__init__(self, line, color)
        self.__vertices = points
        
    def print(self):
        print('PolylineG')
        for p in pol:
            p.print()
            
#Create points
p1 = Point(45, 45)
p1.print()
p2 = Point(10, 10)
p2.print()

#Getters
x11 = p1.getX()
y11 = p1.getY()

#Setters
p1.setX(27)
p1.setY(29)

#Properties
x1 = p1.x
y1 = p1.y

p1.x = 27
p1.y = 29

#Composition
l = Line(p1, p2)
l.print()

#Composition, polyline
p3 = Point(100, 0)
pol = PolyLine(p1, p2, p3)

#Inheritance
pg = PointG(1,2, 10.0, 30.0)
pg.print()

polgg = PointG(1,2, 10.0, 30.0)
pg.print()

