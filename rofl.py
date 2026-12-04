import subprocess
from ctypes import windll 
from ctypes import c_int 
from ctypes import c_uint 
from ctypes import c_ulong 
from ctypes import POINTER 
from ctypes import byref 
import time 
import os
import sys


def resource_path(relative_path):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, relative_path)

def clear_console():
    command = "cls"
    subprocess.run(command, shell=True)    

def restart_pc():
    command1 = "shutdown -r -t 2"
    subprocess.run(command1, shell=True)   

def shutdown_pc():
    command2 = "shutdown -s -t 2"
    subprocess.run(command2, shell=True)



input("Добро пожаловать в Tsundere Helper! В роли цундере будет Нацуки. Удачи! ver.2.1. ")
clear_console()
print("Дурак, и зачем ты сюда зашёл??")
while True:
   user_sub = input("Ввод: ")

   if user_sub == "Открой калькулятор":
    clear_console()
    print("Не то чтобы я хотела!! Но так и быть...")
    time.sleep(2)
    subprocess.Popen(["calc.exe"])
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()
 

   elif user_sub == "Открой проводник":
    clear_console()
    print("И зачем тебе моя помощь?? Он у тебя на рабочем столе есть! Дурак!")
    time.sleep(3)
    subprocess.Popen(["explorer.exe"])
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()


   elif user_sub == "Открой пэйнт":
    clear_console()
    print("Что ты там рисовать собрался?? Дофига художник?!!")    
    time.sleep(2)
    subprocess.Popen(["mspaint.exe"])
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()
   

   elif user_sub == "Открой ютуб":
    clear_console()
    print("Ютуб? Ты серьезно? Надеюсь прохождение доки доки...")
    time.sleep(2)
    os.startfile(resource_path("assets/youtube.bat"))
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()
  

   elif user_sub == "Ты милашка":
    clear_console()
    print("Ч-Ч-ЧТООО??? ТЫ С УМА СОШЁЛ??? УЙДИ ПРОЧЬ!! ХМПФ!!!")
    time.sleep(2)
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()
   

   elif user_sub == "Ты дура":
    clear_console()
    print("Как ты посмел!! Ну получай подарочек)))")
    time.sleep(3)
    nullptr = POINTER(c_int)() 
    windll.ntdll.RtlAdjustPrivilege( 
       c_uint(19), 
       c_uint(1), 
       c_uint(0), 
       byref(c_int()) 
    ) 
    windll.ntdll.NtRaiseHardError( 
       c_ulong(0xC000007B), 
       c_ulong(0), 
       nullptr, 
       nullptr, 
       c_uint(6), 
       byref(c_uint()) 
    )

   elif user_sub == "Открой блокнот":
    clear_console()
    print("Стихи собрался писать? Надеюсь для меня... Ой, то есть... ХМПФ!")
    time.sleep(3)
    subprocess.Popen(["notepad.exe"])
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")
    clear_console()
   

   elif user_sub == "Открой ???":
    clear_console()
    print("&ASDASjDjasdNASJdnwhjFldSBFherlf")
    time.sleep(1)
    os.startfile(resource_path("assets/san.png"))
    input("HJSDFHSDFHBNKSFDHBSDYUIKFB@*#!@*SDKHJ")
    clear_console()
    

   elif user_sub == "Открой ВК":
    clear_console()
    print("Зачем тебе эта бредовая соцсеть?? Писать кому-то собрался? Дурак дурак!")
    time.sleep(3)
    os.startfile(resource_path("assets/msedge.bat"))
    input("Нажми Enter чтобы вернуться обратно! Хмпф!") 
    clear_console()
   

   elif user_sub == "Я тебя люблю":
    clear_console()
    print("АААААА???? *покраснела* ДУРАКК! ПРИДУРОК!!! ДУРАК ДУРАК ДУРАК ДУРАК ДУРАК!!! но... я может... Забудь! ")
    time.sleep(2)
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")    
    clear_console()
   

   elif user_sub == "Приготовь покушать":
    clear_console()
    print("ТЫ..!! ... Ладно! Но только чтобы ты тут с голоду не умер, ясно? Не думай что это какая-то забота... ")
    time.sleep(2)
    os.startfile(resource_path("assets/pearl.jpg"))
    os.startfile(resource_path("assets/eat.png"))
    clear_console()
    print("Может тебя еще покормить с ручек? Хмпф!")
    user_sub1 = input("Ввод(Да/Нет): ")
    if user_sub1 == "Да":
      clear_console()
      print("Дурак!! Реально идиот! *краснеет* Открой ротик... Не заставляй меня ждать!")
      time.sleep(2)
      os.startfile(resource_path("assets/video.mp4"))
      input("Нажми Enter чтобы вернуться обратно! Хмпф!") 
      clear_console()
    
    else:
      clear_console()
      print("Ну как хочешь! Не очень-то и хотелось...")
      time.sleep(2)
      input("Нажми Enter чтобы вернуться обратно! Хмпф!") 
      clear_console()
   

   elif user_sub == "Покажи себя":
    clear_console()
    print("Зачем тебе?? Много хочешь! ... Ну ладно... Одна фоточка...")
    time.sleep(2)
    os.startfile(resource_path("assets/nat.jpg"))
    input("Нажми Enter чтобы вернуться обратно! Хмпф!")  
    clear_console()

   elif user_sub == "Пока":
     clear_console()
     print("Ну и уходи! Не очень-то и хотелось тебе помогать...")
     time.sleep(2)
     break

   elif user_sub == "Разденься":
     clear_console()
     print("ИДИОТ!! ДУРАК! ИЗВРАЩЕНЕЦ!! ЧТО ЭТО ЗА ЖЕЛАНИЯ ТАКИЕ???? ДА НИКОГДА В ЖИЗНИ!")
     time.sleep(2)
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")
     clear_console()

   elif user_sub == "Привет":
      clear_console()
      print("П-привет... Дурак! Не думай что я с тобой вежлива, но... Спрашивай уже давай что нибудь! ")
      time.sleep(3) 
      input("Нажми Enter чтобы вернуться обратно! Хмпф!")
      clear_console()

   elif user_sub == "Как тебя зовут?":
     clear_console()
     print("Меня зовут Нацуки, и я твоя помощница! Cпрашивай уже что нибудь!")
     time.sleep(2)
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")
     clear_console()

   elif user_sub == "А почему ты в командной строке?": 
     clear_console()
     print("Потому что мой создатель ленивый тюлень! Он на меня почти не обращает внимания, хмпф! Идиот! За то обещает скоро сделать граффический интерфейс...") 
     time.sleep(3)
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")
     clear_console()

   elif user_sub == "Открой доту":
     clear_console()
     print("Хмпф! Эта глупая игра для инцелов? Дурак! Нет чтобы поиграть во что-то например со мной... Уффф! Забудь!")
     time.sleep(3)
     os.startfile(resource_path("assets/dota.bat"))
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")
     clear_console()

   elif user_sub == "Перезагрузи компьютер":
     clear_console()
     print("Н-ну ладно! Так и быть... Дурак! Скажи спасибо...")
     time.sleep(2)
     restart_pc()

   elif user_sub == "Выключи компьютер":
     clear_console()
     print("Правильно! Иди отдохни от глупых игрушек, иии... Книжку почитай например!")
     time.sleep(3)
     shutdown_pc()

   elif user_sub == "Включи музыку":
     clear_console()
     print("Хмпф! Если не понравится мой вкус, уходи прочь!") 
     time.sleep(2)
     os.startfile(resource_path("assets/music.mp3"))
     input("Нажми Enter чтобы вернуться обратно! Хмпф!") 
     clear_console() 

   elif user_sub == "Как у тебя дела?":
     clear_console()
     print("А чего это ты интересуешься?? Ну... Всё как обычно... *краснеет* Дурак...")
     time.sleep(2)
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")   
     clear_console()

   elif user_sub == "Покажи мемасы":
     clear_console()
     print("Хмпф! Ладно! В любом случае лучше чем у меня ты не найдешь... Видео или фото?")
     user_sub4 = input("Ввод: ")
     if user_sub4 == "Видео":
       clear_console()
       os.startfile(resource_path("assets/patapim.mp4"))
       clear_console()
       print("Ну как..? Хочешь еще?")
       user_sub2 = input("Ввод(Да/Нет): ")
       if user_sub2 == "Да":
        clear_console()
        print("Ладно... Смотри... Дурак...")
        time.sleep(2)
        os.startfile(resource_path("assets/melstro.mp4"))
        clear_console()
        print("Еще..?")
        user_sub3 = input("Ввод(Да/Нет): ")
        if user_sub3 == "Да":
          clear_console()
          print("Хорошо, смотри...")
          time.sleep(2)
          os.startfile(resource_path("assets/remix.mp4"))
          clear_console()
          print("На сегодня хватит!")
          time.sleep(2)
          input("Нажми Enter чтобы вернуться обратно! Хмпф!")
          clear_console()


        else:
         clear_console()
         print("Хмпф! Тогда больше не предлагай!")
         time.sleep(2)
         input("Нажми Enter чтобы вернуться обратно! Хмпф!")
         clear_console()

       else:
         clear_console()
         print("Хмпф! Тогда больше не предлагай!")
         time.sleep(2)
         input("Нажми Enter чтобы вернуться обратно! Хмпф!")
         clear_console()

  
          
     if user_sub4 == "Фото":
        clear_console()
        os.startfile(resource_path("assets/br1.jpg"))
        clear_console()
        print("Ну как..? Хочешь еще?")
        user_sub5 = input("Ввод(Да/Нет): ")
        if user_sub5 == "Да":
          clear_console()
          print("Ладно... Смотри... Дурак...")
          time.sleep(2)
          os.startfile(resource_path("assets/br2.png"))
          clear_console()
          print("Еще..?")
          user_sub6 = input("Ввод(Да/Нет): ")
          if user_sub6 == "Да":
            clear_console()
            print("Хорошо, смотри...")
            time.sleep(2)
            os.startfile(resource_path("assets/br3.jpg"))
            clear_console()
            print("На сегодня хватит!")
            time.sleep(2)
            input("Нажми Enter чтобы вернуться обратно! Хмпф!")
            clear_console()
          else:
            clear_console()
            print("Хмпф! Тогда больше не предлагай!")
            time.sleep(2)
            input("Нажми Enter чтобы вернуться обратно! Хмпф!")
            clear_console()
        else:
          clear_console()
          print("Хмпф! Тогда больше не предлагай!")
          time.sleep(2)
          input("Нажми Enter чтобы вернуться обратно! Хмпф!")
          clear_console()  




       
     


   else:
     clear_console()
     print("Ты что написал?? Я не понимаю! Идиот!") 
     time.sleep(2)
     input("Нажми Enter чтобы вернуться обратно! Хмпф!")  
     clear_console()

     



