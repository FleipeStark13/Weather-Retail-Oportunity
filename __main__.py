from utils.win_notify import notify
from time import sleep
from utils.getWeather import GetWeather
from utils.saveData import HandleData
SECONDS = 60
MINUTES = 30
SLEEP_TIME = SECONDS * MINUTES


while True:
    temp, max_, min_ = GetWeather()
    if max_ >= 34:
        notify("Oportunidade Calor", "Ótima oportunidade de ofertas de calor!")

    elif min_ <= 17:
        notify("Oportunidade Frio", "Ótima oportunidade de ofertas de frio!")
    else:
        notify("Sem oportunidades!", "Sem oportunidades!")
    
    try:
        save_data = HandleData(max_, min_, temp)
        if save_data:
            print("Success to save data!")
        else:
            print("Can't save data!")
    except Exception as err:
        print(err)
    sleep(SLEEP_TIME)
    