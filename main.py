#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []
    with open(filename, mode="r", encoding="utf8") as f:  # ouvre le fichier en lecture
        for line in f:  # parcours chaque ligne du fichier
            s = line.strip()  # supprime les espaces et le \n de fin
            if not s:  # si la ligne est vide
                continue  # on passe à la suivante
            parts = s.split(",")  # coupe la ligne en morceaux séparés par des virgules
            row = [int(p) for p in parts]  # convertit chaque morceau en entier
            l.append(row)  # ajoute cette liste d'entiers dans l
    return l

def get_list_k(data, k):
    l = data[k]
    return l

def get_first(l):
    return l[0]

def get_last(l):
    return l[-1]

def get_max(l):
    return max(l)

def get_min(l):
    return min(l)

def get_sum(l):
    return sum(l)


#### Fonction principale


def main():
    pass
    # data = read_data(FILENAME)
    # for i, l in enumerate(data):
    #     print(i, l)
    # k = 37
    # print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
