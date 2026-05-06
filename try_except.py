# try:
#     b = 100 / 0
# except ZeroDivisionError as zde:
#     print('you bokchod you devide somwthng by zero')
#     print(zde)

# print('hello genius')

# try :
#     file = open('H:/phitroncodes/TESS.txt' , 'r')

# except Exception as error:
#     print(error)
# else :
#     print(file.read())

# finally :
#     print('now i can find the path of a file easily')

# a_friends = set(input('enter your friends : ').split())
# b_firends = set(input('enter your friends name : ').split())

# mutual_friends = a_friends.intersection(b_firends)
# print(mutual_friends)
# Unique_to_A = a_friends.difference(b_firends)
# print(Unique_to_A)

# unique_to_B = b_firends.difference(a_friends)
# print(unique_to_B)

# total_unique = a_friends.union(b_firends)
# print(len(total_unique))

# class and object

class car:
    catagory = 'Electronics'
    def __init__ (self ,model ,  fuel , hspeed ,charge = 100):
        self.fuell = fuel
        self.hspeed = hspeed
        self.modell = model
        self.charge = charge
    def charger(self , hour):
        self.charge += hour

    def finish(self , lap):
        if (self.charge) <= 0:
            print('no charge')
        
        else:
            self.charge  -= lap
            print(f'{self.modell} completed the track. remainig charge {self.charge}')
volvo = car('nano' , 'diesel' , '200')
tesla = car('cyber track' , 'battery' , '250')
Audi = car('a8' , 'octane' , '300')

print(volvo.charge)

# volvo.finish(30)
# print(volvo.charge)

# print(tesla.charge)
# tesla.finish(100)
# print(tesla.charge)
# tesla.finish(3)
# tesla.charger(3)
# print(tesla.charge)
# tesla.finish(3)
# tesla.finish(3)
# tesla.charger(300)
# print(tesla.charge)

class electricCar(car):
    def __init__(self , model ,  fuel , hspeed , processor ):
        super().__init__(model , fuel , hspeed)
        self.processor = processor

    def fcharger(self , hour):
        print('fast charging in progress')
        super().charger(hour)
bwd =electricCar('suv' , 'gasoline' , '400' , 'chinese' )

print(vars(bwd))
 
 
bwd.fcharger(90000)

print(bwd.charge) 

class colingsystem :
    def __init__(self , coolingmethod):
        self.colingmethod = coolingmethod


    def cooling_on(self):
        print(f'the system is cooled by a{self.colingmethod}')

class best_cars(electricCar , colingsystem):
    def __init__(self , model , fuel , hspeed , processor, coolingmethod):
        electricCar.__init__(self , model , fuel , hspeed , processor)
        colingsystem.__init__(self , coolingmethod)

bestCar = best_cars('BMW' , 'octane' , '349' , 'German' , 'OilCooled')

print(bestCar.colingmethod)
(bestCar.charger(3435546))
print(bestCar.charge)
print(bestCar.modell)
bestCar.cooling_on()




