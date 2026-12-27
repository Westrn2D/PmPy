import getpass , keyring , hashlib , os , requests

pin = ""

def Setup():
    global pin 
    SERVICE = "PmPy_test"
    USER = getpass.getuser() + "_test"
    pin = getpass.getpass("Set passphrase: ")
    pin_byte = pin.encode("utf-8")
    salt_ = os.urandom(16)
    pin = hashlib.scrypt(pin_byte , salt=salt_ , n=2**14, r=8 , p=1 , dklen=32)
    keyring.set_password(SERVICE, USER, pin)
    pin = None
    with open("PM_S.txt" , "wb") as f:
        f.write(salt_)
    salt_ = None 
