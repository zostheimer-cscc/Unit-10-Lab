"""
Program Name: Unit_10_Lab

Author: Zachary Ostheimer

Purpose: This program is an OOP based word frequency analyzer

Starter Code: No starter code was used.

Date: 2026-03-15

"""

import string                                        
from pathlib import Path                             
 
 
class WordAnalyzer:
 
    def __init__(self, filepath):
        self.__path = Path(filepath)                 
        #store the filepath as object
        self.__frequencies = {}                      
        #empty dictionary to hold word counts
 
    def process_file(self):
        try:
            if not self.__path.exists():             
                #check if file exists
                raise FileNotFoundError
 
            table = str.maketrans('', '', string.punctuation)  
            #build a table to strip punctuation
 
            with self.__path.open('r', encoding='utf-8') as file:  
                for line in file:                    
                    line = line.translate(table)     
                    line = line.lower()              
                    words = line.split()             
 
                    for word in words:               
                        if word in self.__frequencies:
                            self.__frequencies[word] += 1   
                            #word seen before add 1
                        else:
                            self.__frequencies[word] = 1    
                            #first time seeing this word
 
            return True                              
 
        except FileNotFoundError:
            print("Error: File not found.")          
            return False                             
 
    def print_report(self):
        sorted_words = sorted(self.__frequencies.keys())    
 
        for word in sorted_words:
            count = self.__frequencies[word]
            print(f"{word:<15} :: {count}")        
 
 
def main():
    files = {
        "1": Path("monte_cristo.txt"),              
        "2": Path("treasure_island.txt"),
        "3": Path("Tarzan.txt"),
        "4": Path("princess_mars.txt")
    }
 
    labels = {
        "1": "The Count of Monte Cristo",           
        "2": "Treasure Island",
        "3": "Tarzan of the Apes",
        "4": "A Princess of Mars"
    }
 
    while True:
        print("\n--- Word Analyzer ---")
        print("Please select a file to analyze:")
 
        for key in files:
            print(f"{key}. {labels[key]}")           
        print("5. Exit")
 
        choice = input("\nEnter your choice (1-5): ") 
        #ask the user to pick
 
        if choice == "5":
            print("\nGoodbye!")
            break                                    
         #exit the loop and end the program
 
        elif choice in files:
            filepath = files[choice]                 
            print(f"\nProcessing '{filepath.name}'...")  
 
            analyzer = WordAnalyzer(filepath)        
            #create a WordAnalyzer for this file
            success = analyzer.process_file()        
 
            if success:
                print()
                analyzer.print_report()              
            #print the alphabetical word report
 
            input("\nPress Enter to return to the menu...")  
 
        else:
            print("\nInvalid choice. Please select from 1-5.")  # handle bad input
            input("\nPress Enter to return to the menu...")

if __name__ == '__main__':
    main()   