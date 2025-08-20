# class person:
#                def __init__(self,name,age):
#                        self.name=name
#                        self.age=age
#                def __str__(self):
#                        return f"{self.name} is {self.age} years old"
#                def __repr__(self):
#                        return f"person '{self.name}' ,{self.age}"
# p = person("ram",25)
# print(p)

# class course:
#         def __init__(self,topics):
#                 self.topics=topics
#         def __len__(self):
#                 return len(self.topics)

# c = course(["HtML","css",'python'])
# print(len(c))
class mylist:
               def __init__(self,data):
                       self.data=data
               def __getitem__(self,index):
                       return self.data[index]

m1=mylist([10,20,30,40])
print(m1[1])
print(m1[3])


#operator oveloading
class number:
        def __init__(self,value):
                self.value=value
        def __add__(self,other):
                 return number(self.value + other.value)
x = number(56)
y = number(100)
result= x + y
print(result.value)