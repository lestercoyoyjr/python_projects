import csv

with open("/Users/lestercch/dev/python_projects/Archivos/ejemplo.csv") as archivo:
    reader = csv.reader(archivo)
    for row in reader:
        print("\n",row)