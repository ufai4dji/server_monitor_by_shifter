import shutil
import os
import logging
import subprocess
from datetime import datetime

# 1. Настройка логов
# Будем записывать всё в файл 'server_monitor.log'
logging.basicConfig(
    filename='server_monitor.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def check_disk_space():
    # Приветствие с именем компьютера или сервера 
    hostname = os.uname().nodename
    print(f"--- Мониторинг системы: {hostname} ---")


    # Получаем реальные данные о диске
    total, used, free = shutil.disk_usage('/')
    total_gb = total // (2**30)
    free_gb = free // (2**30)
    percent_free = (free / total) * 100
    
    msg = f"Диск: {total_gb}GB всего, свободно {free_gb}GB ({percent_free:.1f}%)"
    print(msg)
    logging.info(f"Проверка диска: {msg}")


    # Предупреждение если свободно меньше 5 гигабайт
    if free_gb < 10:
        warning_msg = f"СОВЕТУЕМ ОБРАТИТЬ ВНИМАНИЕ НА ТО, ЧТО НА СЕРВЕРЕ {hostname} ОСТАЛОСЬ ВСЕГО {free_gb}GB!"
        print(warning_msg)
        logging.warning(warning_msg) #Предупреждение записывается в логаъ

def clear_logs():
    print("Очистка логов...")
    # Очищаем файл логов, просто открыв его в режиме записи 'w' (это стирает старое)
    with open('server_monitor.log', 'w'):
        pass
    print("Логи очищены")
    logging.info("Пользователь очистил файл логов")

# Основной цикл программы
running = True

while running:
    vibor = input(" Выберите действие: [1] - Проверить место, [2] - Очистить логи, [3] - Выйти, вводить тут --->")
    
    if vibor == '1':
        check_disk_space()
    
    elif vibor == '2':
        # Можно оставить очистку экрана через subprocess, но логи теперь в файле
        subprocess.run("clear", shell=True)
        clear_logs()
        
    elif vibor == '3':
        print("Выход...")
        logging.info("Работа завершена.")
        running = False
        
    else:
        print("Эээ, тут нету такой команды... есть 3 действия, что значат можно увидеть если посмотреть на то, что скрипт выдал первым!")
        logging.warning(f"Пользователь ввел несуществующую команду: {vibor}")
