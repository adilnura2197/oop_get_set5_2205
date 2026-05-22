class Hodim:
    def __init__(self, ism, maosh):
        self.ism = ism
        self.__maosh = maosh

    def get_maosh(self):
        return self.__maosh

    def set_maosh(self, maosh):
        if maosh > 0:
            self.__maosh = maosh
            print("Maosh yangilandi")
        else:
            print("Noto'g'ri maosh")


h1 = Hodim("Vali", 4000)
print(h1.get_maosh())
