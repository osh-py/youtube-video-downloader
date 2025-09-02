from pytubefix import YouTube
import subprocess as cmd
import os
import time
print(r'''
 _____                                                                                                  _____ 
( ___ )------------------------------------------------------------------------------------------------( ___ )
 |   |                                                                                                  |   | 
 |   | __     _____ ____  _____ ___    ____   _____        ___   _ _     ___    _    ____  _____ ____   |   | 
 |   | \ \   / /_ _|  _ \| ____/ _ \  |  _ \ / _ \ \      / / \ | | |   / _ \  / \  |  _ \| ____|  _ \  |   | 
 |   |  \ \ / / | || | | |  _|| | | | | | | | | | \ \ /\ / /|  \| | |  | | | |/ _ \ | | | |  _| | |_) | |   | 
 |   |   \ V /  | || |_| | |__| |_| | | |_| | |_| |\ V  V / | |\  | |__| |_| / ___ \| |_| | |___|  _ <  |   | 
 |   |    \_/  |___|____/|_____\___/  |____/ \___/  \_/\_/  |_| \_|_____\___/_/   \_\____/|_____|_| \_\ |   | 
 |___|                                                                                                  |___| 
(_____)------------------------------------------------------------------------------------------------(_____)
      
      
''')
while True:
    url = input("Enter video url: ")
    name = input("Enter file name: ").strip()

    print("------------------")
    print("1 -> Video \n2 -> Audio")
    situation = ""

    while True:
        option = input("Select: ")

        if option == "1":
            os.system("dir E:\\videolar")
            yol = input("Enter file or create: ").strip()
            newName = f"osh.com - {name}.mp4"
            yt = YouTube(url).streams.get_highest_resolution().download(f"E:/videolar/{yol}", filename=newName)
            break
        elif option=="2":
            os.system("dir E:\\sesler")
            yol = input("Enter file or create: ").strip()
            newName = f"osh.com - {name}.m4a"
            YouTube(url).streams.get_audio_only().download(f"E:/sesler/{yol}", filename=newName)
            break
        else:
            print("hatali seçim")
        
        

      

        

    print(r'''
 ____  _   _  ____ ____ _____ ____  
/ ___|| | | |/ ___/ ___| ____/ ___| 
\___ \| | | | |  | |   |  _| \___ \ 
 ___) | |_| | |__| |___| |___ ___) |
|____/ \___/ \____\____|_____|____/ 

    ''')
    cevap  = input("Tekrarlamk ister misiniz? (Y/n): ").lower()
    print("\n")
    if cevap == "n":
        break



print("Exit...")
cmd.call("pause", shell=True)


