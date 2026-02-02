#!/usr/bin/env python3
import json
import os
import sys

def add_rule(pattern):
    rules_path = 'rules.json'
    if os.path.exists(rules_path):
        with open(rules_path, 'r') as f:
            rules = json.load(f)
    else:
        rules = {"keywords": [], "regex": []}
    
    if pattern not in rules["keywords"]:
        rules["keywords"].append(pattern)
        with open(rules_path, 'w') as f:
            json.dump(rules, f, indent=2)
        print(f"Added rule: {pattern}")
    else:
        print(f"Rule already exists: {pattern}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        add_rule(sys.argv[1])
    else:
        print("Usage: add_rule.py <pattern>")
