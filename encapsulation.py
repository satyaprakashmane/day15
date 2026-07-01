class student:
    def __init__(self):
        self.name="samruddhi"
        self.__age=21

    def vote(self,__age):
        self.__age=__age
        if __age >=18:
            print("selected for vote")
        else:
            print("age not complete")

s=student()
print(s.name)
s.vote(22)