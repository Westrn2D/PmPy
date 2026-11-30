import getpass , keyring , hashlib , os , requests
def Setup():
    SERVICE = "PmPy"
    USER = getpass.getuser()
    def getpasspharse():
        pin = getpass.getpass("Set passphrase: ")
    return pin
    if len(pin) > 12:
        pass
    elif len(pin) < 12:
        getpasspharse()
    salt_ = [os.urandom(16)]
    pin = hashlib.scrypt(pin , salt=salt_ , n=2**14, r=8 , p=1 , dklen=32)
    keyring.set_password(SERVICE, USER, pin)
    pin = None
    with open("PM_S.txt" , "w") as f:
        f.write(salt_)
