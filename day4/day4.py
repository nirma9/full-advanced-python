# class myclass:
#                pass
# myclass= type('myclass',(),{})

# class autoregister(type):
#                registry = []
#                def __new__(cls,name,bases,attrs):
#                     new_class=super().__new__(cls,name,bases,attrs)
#                     cls.registry.append(new_class)
#                     return new_class
               
# class base(metaclass=autoregister):
#         pass
# class A(base):
#         pass
# class b(base):
#         pass
# print(autoregister.registry)


