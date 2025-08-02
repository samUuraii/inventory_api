import time

# -----------------------------------------------BAD-------------------------------------------------------------
#! FIXME: The issue with this is that the start/finish logging is repeated in every function.
#! If we want to change the logging style we would have to edit every function
#TODO: fix by using WRAPPER. THIS IS BAD CODE
def process_payment_bad(amount):
    print("Starting process_payment")
    time.sleep(5)
    print(f"Processing payment of ${amount}")
    time.sleep(5)
    print("Finished process_payment")

def send_email_bad(recipient):
    print("Starting send_email")
    time.sleep(5)
    print(f"Sending email to {recipient}")
    time.sleep(5)
    print("Finished send_email")

# process_payment_bad(100)
# send_email_bad("sambidonne@gmail.com")

# ------------------------------------------------HALF-GOOD------------------------------------------------------------

#FIXME: applying wrapper here
def log_wrapper(func):
    def wrapped_function(*args, **kwargs):
        print(f"Starting {func.__name__}")
        time.sleep(5)
        result = func(*args, **kwargs) #* Calls the original function
        time.sleep(5)
        print(f"Finished {func.__name__}")
        time.sleep(5)
        return result
    return wrapped_function

def process_payment(amount):
    print(f"Processing payment of ${amount}")

def send_email(recipient):
    print(f"Sending email to {recipient}")

# Apply wrapper manually
process_payment = log_wrapper(process_payment)
send_email = log_wrapper(send_email)

process_payment(100)
send_email("sambidonne@dfg.com")
# --------------------------------------------------BEST----------------------------------------------------------
def log_decorator(func):
    def wrapped_function(*args, **kwargs):
        print(f"Starting {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapped_function

@log_decorator
def best_process_payment(amount):
    print(f"Processing payment of amount {amount}")

@log_decorator
def best_send_email(recipient):
    print(f"Sending email to {recipient}")

best_process_payment(100)
send_email("samb@osdjfgn")