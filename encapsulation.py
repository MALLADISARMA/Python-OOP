class EncapsulationExample:
    def __init__(self):
        self.__private_var = 42  # private variable

    def get_var(self):
        return self.__private_var

    def set_var(self, value):
        self.__private_var = value

obj = EncapsulationExample()
print(obj.get_var())  # Access private variable via getter
obj.set_var(100)
print(obj.get_var())
