#function which modifies the other function
# wrapper new function around original function

# args all possitons kwargs all keys

def handle_errors(func):

    def wrapper (*args, **kwargs):

        try:
            return func(*args, **kwargs) # return original function
        
        except Exception as e:
            print ("Error", e)
    return wrapper
    

