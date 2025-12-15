import platform
import psutil

def AfficheDataPc () :
    systemExploit = platform.system()
    systemVersion = platform.version()
    architecture = platform.architecture()
    hostname = platform.node()

    pythonv = platform.python_version()
    coeurLogiques = psutil.cpu_count()
    coeurPhysique = coeurLogiques /2
    utilisation = psutil.cpu_percent(interval=1)

    total = round(psutil.virtual_memory().total /(1024**3),2)
    disponible = round(psutil.virtual_memory().free /(1024**3),2)
    percentUtilisation = psutil.virtual_memory().percent
    
    percentDisques = psutil.disk_usage('/').percent
    percentDisquesHome = psutil.disk_usage('D:').percent
    print("=" * 3 + " SysWatch v1.0 " + "=" * 3 +"\n" )
    print("=== Système ===")
    print("OS: " +systemExploit)
    print("Version: "+systemVersion)
    print("Architectrue: "+architecture[0])
    print("Hostname: "+hostname)
    print("Python: "+pythonv+"\n")
    print("=== CPU ===")
    print("Coeurs physiques:",coeurPhysique)
    print("Coeurs logiques:",coeurLogiques)
    print("Utilisation:",utilisation)
    print("\n=== Mémoire ===")
    print("Total: "+ str(total)  + " GB")
    print("Disponible: "+ str(disponible)+" GB")
    print("Utilisation:" +str(percentUtilisation)+"%\n")
    print("=== Disques ===")
    print("/ : " + str(percentDisques)+ "% utilisé")
    print("/home : " +str(percentDisquesHome) + "% utilisé")

AfficheDataPc()