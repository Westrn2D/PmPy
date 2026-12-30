# PIN sequence
import getpass , keyring, os , hashlib

# Custom exception classes
class Key_Missing(Exception):
    pass

# Password Prompt function
def PasspharsePrompt(TEMP):
    try:
        with open("PM_S.txt" , "rb") as f:
            salt__ = f.read()
        PIN = getpass.getpass(prompt='passphrase:' , stream=None)
        PIN_byte = PIN.encode()
        PIN =  hashlib.scrypt(PIN_byte , salt=salt__ , n=2**14, r=8 , p=1 , dklen=32)
        PIN = str(PIN)
        if PIN == TEMP:
            # print("1") # DEBUG
            pass
        elif PIN != TEMP:
            # print("5") # BEBUG
            quit()
    finally:
        PIN = None
        TEMP = None
        salt__ = None


# Variables for keyring

SERVICE = "PmPy_test"
USER = getpass.getuser() + "_test"

if keyring.get_password(SERVICE , USER) is None:
    
    try: # Opens PIN setup
        import PIN_PMPY_SETUP_test_source
        PIN_PMPY_SETUP_test_source.Setup()
    except ModuleNotFoundError: 
       print("[WARNING] PIN_SETUP doesn't exist.")
    finally:
       LoadPass_TMP = keyring.get_password(SERVICE , USER)  # loads password from keyring
       
       
    PasspharsePrompt(LoadPass_TMP)



else:
    LoadPass_TMP = keyring.get_password(SERVICE , USER) # also loads password from keyring 
    PasspharsePrompt(LoadPass_TMP)
    
# End of pin sequence
from cryptography.fernet import Fernet, InvalidToken
import json , time
#Vars:

masterdict = {}
tempdict = {}
y = 0

Flag = True 

#Loading key path
KEY_PATH = "PasswordManager.key"

CustomPathQ = input("Do you want to input a custom path ( y / n ):")
CustomPathQ = CustomPathQ.upper()
if CustomPathQ == "Y":
    CustomPath = input("Custom path (Replace the '>' with slashes) e.g. 'E:>Key>PasswordManager.key'\n>")
    if os.path.exists(CustomPath):
        KEY_PATH = CustomPath
    else:
        print("Path does not exist returning to default.")
elif CustomPathQ == "N":
    pass

                    

# loads a key or generates a new one if a key is not found

try:
    with open(KEY_PATH, "rb") as f:
        key = f.read()
except FileNotFoundError:
    if os.path.exists("KEY_EXISTENCE.txt"):
        raise Key_Missing("The key is not available at the provided location.")
    else:
        key = Fernet.generate_key()
        with open(KEY_PATH, "wb") as f:
            f.write(key)

f = Fernet(key)




#======================================#

# Functions:

def NewProfile(KEY=f):
    global tempdict
    NewItemName = input("New Login Username: ")
    NewItemPasswrd = input("New Login Password: ")
    Profile = NewItemName
    PF_Password = NewItemPasswrd
    token = KEY.encrypt(PF_Password.encode('utf-8'))
    PF_Password = token
    tempdict[NewItemName] = token.decode("utf-8")
    print("New profile created.")
    

def SaveNewProfile():
    global tempdict
    userinpt = input("Are you sure you want to save? (y / n) ").lower().strip()
    if userinpt in ("y", "yes"):
        with open("PasswordPmPy.json", "w", encoding="utf-8") as File:
            json.dump(tempdict, File)
        print("Profile saved.")


def LoadStoredProfiles():
    global masterdict
    try:
        with open("PasswordPmPy.json", "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                obj = json.loads(line)
                masterdict = obj
    except FileNotFoundError:
        with open("PasswordPmPy.json", "w", encoding="utf-8") as f:
            f.close()


def GetProfile():
    global masterdict
    global tempdict
    global f
    userinpt = input("Enter profile name: ").strip()
    print("--------------------------------")
    if userinpt in tempdict:
        print(f"There is a profiled named {userinpt} that isn't saved.")
        DecryptedPass = f.decrypt(tempdict[userinpt].encode("utf-8"))
        print(DecryptedPass)
    else:
        print(f"There isn't a not-saved profile named {userinpt}:")
    print("----------------------------------------")
    EncryptedPass = masterdict.get(userinpt)
    if EncryptedPass == None:
        print(f"There isn't a saved profile named {userinpt}:")
    else:
        print(f"There is a profiled named {userinpt} that is saved.")
        DecryptedPass = f.decrypt(EncryptedPass)
        print(f"{DecryptedPass}")
        
        





def DeleteProfile():
    userinpt = input("Profile to be deleted: ").strip()
    try:
        global masterdict
        del masterdict[userinpt]
    except KeyError:
        global tempdict
        del tempdict[userinpt]
    except:
        print("Oops. Something went wrong.\n reselect this action\n by using: 'DELETE' ")
    
    
    
    
#====================================#
#Load Saved profiles
LoadStoredProfiles()
#User input
print("WARNING: If two (or more) profiles have the same name THE LATEST PROFILE CREATED WILL BE KEPT WHILE THE OTHER WILL GET DELETED")
while Flag:
    print("----------------------------------")
    print("options are: SHOW, GET, DELETE, SAVE, NEW, EXIT")
    CMD = input("> ")
    CMD = CMD.upper().strip()
    if CMD == 'NEW':
        NewProfile()
    elif CMD == 'SAVE':
        SaveNewProfile()
    elif CMD == 'DELETE':
        DeleteProfile()
    elif CMD == 'GET':
        GetProfile()
    elif CMD == 'SHOW':
        print("Not saved profiles:")
        print(tempdict)
        print("----------------------------------")
        print("Saved profiles:")
        print (masterdict)
    elif CMD == "EXIT":
        UserInput = input("Are you sure you want to quit? ( y / n ): ")
        if UserInput in ('yes' , 'y'):
            print("Exiting PmPy, all unsaved profiles will be deleted.")
            break
            quit()
        else:
            print("Did not exit.")
    else:
        print("Not valid command.")


