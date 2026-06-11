#!/bin/python3

import math
import os
import random
import re
import sys

#defines the node
class TrieNode:
    def __init__(self):
        self.children = {}
        self.count = 0

#defines the Trie 
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def add(self, name):
        node = self.root
        for char in name:
            #hash table lookup
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            node.count += 1
#find function gets defined here
    def find(self, partial):
        node = self.root
        for char in partial:
            if char not in node.children:
                return 0
            node = node.children[char]
        return node.count
#
# Complete the 'contacts' function below.
#
# The function is expected to return an INTEGER_ARRAY.
# The function accepts 2D_STRING_ARRAY queries as parameter.
#

def contacts(queries):
    trie = Trie()
    results = []
    
    for operation, value in queries:
        if operation == "add":
            trie.add(value)
        elif operation == "find":
            results.append(trie.find(value))
            
    return results


#replaced hackrank's code with this code to allow
#for actual terminal output, hackrank's boilerplatecode resulted in an error
if __name__ == '__main__':
    queries_rows = int(input("Enter number of operations: ").strip())

    queries = []

    
    print(f"Enter your {queries_rows} operations (e.g., 'add ed'):")
    for _ in range(queries_rows):
        queries.append(input().rstrip().split())

   
    result = contacts(queries)


    print("\n--- Results ---")
    print('\n'.join(map(str, result)))

