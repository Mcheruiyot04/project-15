import os

def shut_down():
    
    if os.name == 'nt':
        os.system("shutdown /s /t 1")
    else:
        os.system("sudo shutdown -h now")


shut_down()
