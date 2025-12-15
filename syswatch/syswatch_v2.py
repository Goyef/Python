import collector

def afficher_info_systeme(data_system):
    """
    Affiche les informations système.

    Args:
        data_system (dict): Dictionnaire contenant les informations système.
    """
    for keySystem, valueSystem in data_system.items():
        print (keySystem, valueSystem)

def afficher_cpu(data_cpu):
    """
    Affiche les informations CPU.

    Args:
        data_cpu (dict): Dictionnaire contenant les informations CPU.
    """
    for keyCpu, valueCpu in data_cpu.items():
        print (keyCpu, valueCpu)

def afficher_memoire(data_memoire):
    """
    Affiche les informations mémoire, en convertissant les octets en Go pour total et disponible.

    Args:
        data_memoire (dict): Dictionnaire contenant les informations mémoire.
    """
    for keyMemoire, valueMemoire in data_memoire.items():
        if (keyMemoire == "total" or keyMemoire == "disponible") : 
            valueMemoire = octets_vers_go(valueMemoire)
        print (keyMemoire, valueMemoire)

def afficher_disques(data_disque):
    """
    Affiche les informations des disques, en convertissant les octets en Go pour les tailles.

    Args:
        data_disque (dict): Dictionnaire contenant les informations des disques.
    """
    for keyDisque, valueDisque in data_disque.items():
        if (keyDisque == "disqueCTotal" or keyDisque == "disqueCUtilise" or keyDisque == "disquesDTotal" or keyDisque == "disqueDUtilise") :
            valueDisque = octets_vers_go(valueDisque)
        print (keyDisque, valueDisque)

def octets_vers_go(octets):
    """
    Convertit des octets en giga-octets.

    Args:
        octets (int): Nombre d'octets.

    Returns:
        str: Chaîne représentant la valeur en Go avec " GB".
    """
    GigaOctets = round(octets/(1024**3),2)
    return str(GigaOctets) + " GB"

def collecter_tout(): 
    """
    Collecte et affiche toutes les informations système : système, CPU, mémoire et disques.
    """
    print("=" * 3 + " SysWatch v2.0 " + "=" * 3 +"\n" )
    print("=== Système ===")
    afficher_memoire(collector.collecter_info_systeme())  # Note: Ici c'est afficher_info_systeme qui devrait être appelé, pas afficher_memoire
    print("=== CPU ===")
    afficher_cpu(collector.collecter_cpu())
    print("=== Mémoire ===")
    afficher_memoire(collector.collecter_memoire())
    print("=== Disques ===")
    afficher_disques(collector.collecter_disques())


#afficher_info_systeme(collector.collecter_info_systeme())
#afficher_cpu(collector.collecter_cpu())
#afficher_memoire(collector.collecter_memoire())
#afficher_disques(collector.collecter_disques())
collecter_tout()

