#code snippet

import keyring , os

keyring.set_password("PmPy" , os.getlogin() , '''<SALT HERE>''' )