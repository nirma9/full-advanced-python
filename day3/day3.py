#file handling with context managers
# with open("example.txt",'w') as file:
#                file.write("hello, context manager!....")
#                file.write("\nhello Learners")
#custom context manager
# class mycontext:
#                def __enter__(self):
#                        print("resource setup ho raha h ..")
#                        return 'yeh data __enter__ se aaya hai..'
#                def __exit__(self,exc_type,exc_val,exc_tb):
#                        print("Resource cleanup ho raha hai....")
#                        if exc_type:
#                                print(f"Error aayi : {exc_type}")
#                                return True
# #using our custom context manager
# with mycontext() as data:
#         print(data)
#         raise ValueError("test error")
# __exit__

#context lib ka use

from contextlib import contextmanager
@contextmanager
def my_db_collection():
               print("database connect ho raha hai.....")
               yield "DB Connection Object.."
               print("Database disconnect ho raha hai...")

#using our DB rcontext manager
with my_db_collection() as conn:
        print(f"Using {conn}")



