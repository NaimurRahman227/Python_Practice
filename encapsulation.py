class bank:
    def __init__(self , name , type , balance):
        self.name = name
        self.__type = type
        self.__balance = balance

    def balanceshower(self):
        password = input('enter password to see balance :')

        if password == 'naimur':
            return self.__balance
        
    def typesetter(self, newbalance):
        self.__balance = newbalance
    

soanliBank = bank('naimur' , 'saving' , '5000')

# print(vars(soanliBank))
soanliBank.typesetter('4000000')
print(soanliBank.balanceshower())