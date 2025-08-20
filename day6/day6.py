#memory managemnt:it autotmaticaly allocate and deallocate  during runtiemx=
x=[1,2,3]



#garbage collector:unusedobjects ko automatically delete karna 
a=[1,2,3]
b=a
print(a,b)
del a 
del b

#sys.getsizeof()

import sys
demo = list(range(1000))
print(sys.getsizeof(demo))
import  gc
gc.disable()
gc.collect()

sq = []
for i in range(1000000):
               sq.append(i*i)

def gen_sr(n):
               for i in range(n):
                       yield i*i

sq_gen = (1000000)

print(sys.getsizeof(sq))
print(sys.getsizeof(sq_gen))

