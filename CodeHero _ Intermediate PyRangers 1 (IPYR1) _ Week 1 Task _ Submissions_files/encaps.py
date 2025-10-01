class Payment:
    def __init__(self, price):
        self.__final_price = price + price * 0.1  # the final price attribute is public

    '''def get_final_price(self):
        return self.__final_price

    def set_final_price(self, discount):
        self.__final_price = self.__final_price - (self.__final_price * discount / 100)
'''


book = Payment(10)
book.__final_price = 0
# book.set_final_price(10) # this is to change the protected data in final price
print(book.final_price)
# print(book.get_final_price())
