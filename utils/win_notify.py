from winotify import Notification
import os

def notify(title:str, msg: str):
    ICON_PATH=os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "clima-icon.ico")
    APP_ID="Friday - Weather MK45"
    
    try:
        notification = Notification(
            app_id=APP_ID,
            title=title,
            msg=msg,
            duration='short',
            icon=ICON_PATH
        )
        notification.show()
    except Exception as err:
        print(f"Não foi possível enviar o push - {err}")
