# try block, where we write out code logic.
# except block, when any error occure in try block, then except code will execute. single try block can have multiple except blocks for different errors.
# else block, it will execute it no error occure inside try block.
# finally block, it will always excute no matter try or except which one execute first.
# we can throw error explicitly with 'raise'

# x = 10
# try:
#     print(x)
# except:
#     print("Error")
# else:
#     print("else execute after try")
# finally:
#     print("finally always execute")


try:
    raise Exception("Some error")
    raise TypeError("type error raised")
    print(y)
except NameError:
    print('error:',NameError)
except TypeError:
    print("Error:",TypeError)
except:
    print("error in try block")
else:
    print("else execute after try")
finally:
    print("always execute")