import psutil
import platform #For the OS
import socket #For hostname and IPAddr
import time
from datetime import datetime, timedelta
from pathlib import Path #For folder stuff
import sys #for the sys.exit()  
import os #for the refresh


while True:


    # #Informations sur le processeur :


    cpu_count = psutil.cpu_count() # ➔ Nombre de cœurs du processeur
    print("CPU Core Count:",cpu_count)

    cpu_freq = psutil.cpu_freq() # ➔ Fréquence actuelle du CPU
    print("CPU Frequency:",round(cpu_freq.current,),"MHz")

    cpu_percent = psutil.cpu_percent(interval=0.1) # ➔ Pourcentage d'utilisation CPU
    print("CPU Usage:",cpu_percent,"%")



    # Informations sur la mémoire :


    ram = psutil.virtual_memory() 

    ram_total = round(ram.total / (1024**3), 2) # ➔ RAM totale (en GB)
    print("RAM Total:",ram_total,"GB")

    ram_used = round(ram.used / (1024**3), 2) # ➔ RAM utilisée (en GB)
    print("RAM Used:",ram_used,"GB")

    ram_percent = round((ram.total - ram.available) / ram.total * 100,1) # ➔ Pourcentage d'utilisation de la RAM
    print("RAM Usage :",ram_percent,"%")



    # Informations système générales :


    hostname = socket.gethostname() # ➔ Nom de la machine
    print("Hostname:",hostname)

    os_name = platform.platform() # ➔ Système d'exploitation (distribution et version) 
    print("OS:",os_name)

    boot_timestamp = psutil.boot_time() 
    boot_time = datetime.fromtimestamp(boot_timestamp).strftime("%d/%m/%Y à %H:%M:%S") # ➔ Heure de démarrage du système
    print("Boot Time:", boot_time)

    uptime_seconds = int(time.time() - boot_timestamp) # ➔ Temps écoulé depuis le démarrage (uptime)
    uptime = timedelta(seconds=uptime_seconds)
    print("Uptime:", uptime)
        
    users = psutil.users() # ➔ Nombre d'utilisateurs connectés
    print("Number of Users:",len(users)) 

    IPAddr = socket.gethostbyname(hostname) # ➔ Adresse IP principale
    print("IP Adress:",IPAddr)



    # Informations sur les processus :


    processes = []
    for proc in psutil.process_iter():
        proc.cpu_percent(None)

    time.sleep(0.1)

    for proc in psutil.process_iter(['name', 'cpu_percent','memory_percent']): # ➔ Liste des processus en cours avec leur consommation CPU et RAM  (%)
        #print(proc.info)
        processes.append(proc.info)

    top3 = sorted(processes, key=lambda p: p['memory_percent'], reverse=True)[:3] # ➔ Top 3 des processus les plus gourmands en ressources
    t1, t2, t3= top3
    print("Top 1:", t1['name'], "-", round(t1['memory_percent'], 1), "% RAM")
    print("Top 2:", t2['name'], "-", round(t2['memory_percent'], 1), "% RAM")
    print("Top 3:", t3['name'], "-", round(t3['memory_percent'], 1), "% RAM")



    # Analyse de fichiers :


    dir_path = Path("/home/den/Downloads") # ➔ Analyser un dossier au choix (par exemple /home/votre_utilisateur ou Documents) 


    txt_files = list(dir_path.glob("*.txt")) # ➔ Compter le nombre de fichiers pour ces 4 extensions précises : .txt, .py, .pdf, .jpg
    txt = len(txt_files) 
    print(".txt:",txt)

    py_files = list(dir_path.glob("*.py"))
    py = len(py_files) 
    print(".py:",py)

    pdf_files = list(dir_path.glob("*.pdf"))
    pdf = len(pdf_files) 
    print(".pdf:",pdf)

    jpg_files = list(dir_path.glob("*.jpg"))
    jpg = len(jpg_files) 
    print(".jpg:",jpg)


    total_files = txt + py + pdf + jpg # ➔ Calculer le nombre total de fichiers pour chaque extension
    if total_files == 0:
        print("Choose a directory with files in it")
        sys.exit()  
    print("total :",total_files)


    txt_p = txt / total_files * 100 # ➔ Calculer le pourcentage que représente chaque type de fichier par rapport au total
    print(".txt :",txt_p,"%")

    py_p = py / total_files * 100
    print(".py :",py_p,"%")

    pdf_p = pdf / total_files * 100
    print(".pdf :",pdf_p,"%")

    jpg_p = jpg / total_files * 100
    print(".jpg :",jpg_p,"%")



    # Convertor:

    base_dir = Path(__file__).parent
    html = (base_dir / "template.html").read_text(encoding="utf-8")


    html = html.replace("{{ cpu_count }}", str(cpu_count))
    html = html.replace("{{ cpu_freq }}", str(round(cpu_freq.current)))
    html = html.replace("{{ cpu_percent }}", str(cpu_percent))

    html = html.replace("{{ ram_total }}", str(ram_total))
    html = html.replace("{{ ram_used }}", str(ram_used))
    html = html.replace("{{ ram_percent }}", str(ram_percent))

    html = html.replace("{{ hostname }}", hostname)
    html = html.replace("{{ os_name }}", os_name)
    html = html.replace("{{ boot_time }}", boot_time)
    html = html.replace("{{ uptime }}", str(uptime))
    html = html.replace("{{ users }}", str(len(users)))
    html = html.replace("{{ IPAddr }}", IPAddr)

    html = html.replace("{{ t1 }}", t1['name'])
    html = html.replace("{{ t2 }}", t2['name'])
    html = html.replace("{{ t3 }}", t3['name'])

    html = html.replace("{{ t1_memory }}", str(round(t1['memory_percent'], 1)))
    html = html.replace("{{ t2_memory }}", str(round(t2['memory_percent'], 1)))
    html = html.replace("{{ t3_memory }}", str(round(t3['memory_percent'], 1)))

    html = html.replace("{{ txt }}", str(txt))
    html = html.replace("{{ py }}", str(py))
    html = html.replace("{{ pdf }}", str(pdf))
    html = html.replace("{{ jpg }}", str(jpg))

    html = html.replace("{{ total_files }}", str(total_files))

    html = html.replace("{{ txt_p }}", str(round(txt_p, 1)))
    html = html.replace("{{ py_p }}", str(round(py_p, 1)))
    html = html.replace("{{ pdf_p }}", str(round(pdf_p, 1)))
    html = html.replace("{{ jpg_p }}", str(round(jpg_p, 1)))


    (base_dir / "index.html").write_text(html, encoding="utf-8")
    print("index.html généré !")

    time.sleep(30)







