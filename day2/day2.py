#iterable = koi bhi object loop m directly use 
# nums = [1,2,3]     # list = iterable
# for num in nums:
#                print(num)


#iterator = curretn position ko yd ,next()
# nums = [1,2,3]
# it = iter(nums)
# print(next(it))
# print(next(it))
# print(next(it))
# print(next(it))

#generator = yield lazily produce

# def my_gen():
#                yield 1
#                yield 2
#                yield 3
# gen = my_gen()
# print(next(gen))
# print(next(gen))
# print(next(gen))
# print(next(gen))


#yeild VS return

# def normal_func():
#                return 1
#                return 2
# def gen_func():
#         yield 1
#         yield 2
#         yield 3

# g = gen_func()

# print(next(g))
# print(next(g))
# print(next(g))
# print(next(g))

#memory efficency
# nums = [x for x in range(10000000)]

# nums_gen =  [x for x in range(10000000)]
        

#mini project

import csv 
with open("big_sales",'w',newline="")as file:
               writer= csv.writer(file)
               writer.writerow(['product','quantity','price'])
               writer.writerow(['laptop',2,75000])
               writer.writerow(['mobile',3,150000])
               writer.writerow(['headphones',5,2000])
def reaf_csv_Lune_by_line(filename):
        with open(filename,'r')as file:
                csv_reader = csv.reader(file)
                for row in csv_reader:
                        yield row
for line in reaf_csv_Lune_by_line("big_sales"):
        print(line)
                
                
