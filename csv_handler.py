import csv

def read_jobs(path):
    with open(path, newline='') as file:
        return list(csv.DictReader(file))