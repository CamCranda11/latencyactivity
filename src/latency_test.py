'''
CS 3700 - Networking & Distributed Computing - Fall 2025
Instructor: Thyago Mota
Student:
Description: Activity 02 - Latency Test
'''

import csv
from icmplib import ping

if __name__ == "__main__":

    # Read targets from CSV file
    targets = []
    with open('targets.csv', 'r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            targets.append({
                'Region': row['Region'],
                'IP Address': row['IP Address'],
                'Service / Location': row['Service / Location']
            })

    # TODO: Send a ping to each target and show the result

