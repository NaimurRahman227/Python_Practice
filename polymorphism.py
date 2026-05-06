class camera :
    def __init__(self , resolution):
        self.resolution = resolution

    def take_picture(self):
        print('Photo is taken , smile')

class smartPhone(camera):
    def __init__(self , resolution , pixel):
        super().__init__(resolution)
        self.pixel = pixel
    def take_picture(self):
        print('Photo is taken by Iphone')
class drone(camera):
    def __init__(self , resolution , pixel):
        super().__init__(resolution)
        self.pixel = pixel
    def take_picture(self):
        print('Photo is taken by drone')
class dslr(camera):
    def __init__(self , resolution , pixel):
        super().__init__(resolution)
        self.pixel = pixel
    def take_picture(self):
        print('Photo is taken by dslr')
Iphone16 = smartPhone('4k' , '50')
print(Iphone16.pixel)

Nikkon = dslr('4D' , 20)

Dji = drone('Ultrawide' , 30)

Iphone16.take_picture()

Nikkon.take_picture()