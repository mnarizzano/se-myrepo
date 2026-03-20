def leggi_file(fname):
    f = open(fname,"r", encoding="utf-8")
    righe = f.readlines()
    f.close()
    return righe