import platform
import psutil
from datetime import datetime
def collecter_info_systeme():
    systemExploit = platform.system()
    systemVersion = platform.version()
    architecture = platform.architecture()
    hostname = platform.node()
    infoSystem = {"os": systemExploit, "version": systemVersion, "architecture": architecture[0], "hostname" : hostname}
    return infoSystem

def collecter_cpu():
    coeurLogiques = psutil.cpu_count()
    coeurPhysique = coeurLogiques /2
    utilisation = psutil.cpu_percent(interval=1)
    infoCpu = {"coeurs_physiques" : coeurPhysique, "coeurs_logiques" : coeurLogiques, "utilisation" : utilisation}
    return infoCpu

def collecter_memoire():
    total = psutil.virtual_memory().total
    disponible = psutil.virtual_memory().free
    percentUtilisation = psutil.virtual_memory().percent
    infoMemoire = {"total": total, "disponible" : disponible, "pourcentage" : percentUtilisation}
    return infoMemoire

def collecter_disques():
    partitionsPC = psutil.disk_partitions()
    disqueCPointMontage = partitionsPC[0].mountpoint
    disquesCTotal = psutil.disk_usage('C:').total
    disqueCUtilise = psutil.disk_usage('C:').used
    disqueCpourcentage = psutil.disk_usage('C:').percent
    infoDisque = {"disqueCPointMontage": disqueCPointMontage,"disqueCTotal" :disquesCTotal, "disqueCUtilise" : disqueCUtilise, "disqueCpourcentage" : disqueCpourcentage  }
    try:
        secondDiskpointMontage = partitionsPC[1].mountpoint
        disquesDTotal = psutil.disk_usage('D:').total
        disqueDUtilise = psutil.disk_usage('D:').used
        disqueDpourcentage = psutil.disk_usage('D:').percent
        infoDisque.update({"secondDiskpointMontage": secondDiskpointMontage, "disquesDTotal": disquesDTotal, "disqueDUtilise": disqueDUtilise, "disqueDpourcentage": disqueDpourcentage})
    except:
        infoDisque.update({"secondDiskpointMontage": None, "disquesDTotal": None, "disqueDUtilise": None, "disqueDpourcentage": None})
    return infoDisque

def collecter_tout():
    infoSysteme = collecter_info_systeme()
    infoCpu = collecter_cpu()
    infoMemoire = collecter_memoire()
    infoDisque = collecter_disques()
    timestamp = datetime.now()
    dataPc = {infoSysteme, infoCpu, infoMemoire, infoDisque, timestamp}
    return dataPc


