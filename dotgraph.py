#!/usr/bin/env python3
"""dotgraph - Generate DOT graph from edges. Zero deps."""
import sys
def main():
    directed='--directed' in sys.argv or '-d' in sys.argv
    arrow='->' if directed else '--'
    kind='digraph' if directed else 'graph'
    print(f'{kind} G {{')
    for line in sys.stdin:
        parts=line.strip().split()
        if len(parts)>=2:print(f'  "{parts[0]}" {arrow} "{parts[1]}";')
    print('}')
if __name__=='__main__':main()
