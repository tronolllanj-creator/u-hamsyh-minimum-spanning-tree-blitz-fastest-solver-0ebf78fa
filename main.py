# Minimum Spanning Tree Blitz: Fastest Solver Wins (make.fun)

import os
import sys

def solve():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    
    try:
        files = [f for f in os.listdir(input_dir) if f.endswith('.in')]
    except FileNotFoundError:
        files = []
    
    if not files:
        return
    
    files.sort()
    in_filename = files[0]
    file_id = in_filename[:-3]
    
    in_path = os.path.join(input_dir, in_filename)
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, f"{file_id}.out")
    
    with open(in_path, 'rb') as f:
        content = f.read()
        
    if not content:
        with open(out_path, 'w') as out:
            out.write("-1\n")
        return

    tokens = list(map(int, content.split()))
        
    if not tokens:
        with open(out_path, 'w') as out:
            out.write("-1\n")
        return

    n = tokens[0]
    m = tokens[1]
    
    if n == 1:
        with open(out_path, 'w') as out:
            out.write("0\n")
        return
        
    edges = []
    idx = 2
    for _ in range(m):
        u = tokens[idx]
        v = tokens[idx+1]
        w = tokens[idx+2]
        idx += 3
        if u != v:
            edges.append((w, u, v))
            
    edges.sort()
    
    parent = list(range(n))
    size = [1] * n
    
    def find(i):
        root = i
        while root != parent[root]:
            root = parent[root]
        curr = i
        while curr != root:
            nxt = parent[curr]
            parent[curr] = root
            curr = nxt
        return root

    total_weight = 0
    edges_taken = 0
    target = n - 1
    
    for w, u, v in edges:
        root_u = find(u)
        root_v = find(v)
        if root_u != root_v:
            if size[root_u] < size[root_v]:
                root_u, root_v = root_v, root_u
            parent[root_v] = root_u
            size[root_u] += size[root_v]
            total_weight += w
            edges_taken += 1
            if edges_taken == target:
                break
                
    if edges_taken < target:
        ans = -1
    else:
        ans = total_weight
        
    with open(out_path, 'w') as out:
        out.write(f"{ans}\n")

if __name__ == '__main__':
    solve()
