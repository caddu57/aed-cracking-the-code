def has_cycle(graph: dict[str, list[str]]) -> bool:
    passed = set()
    passing = set()

    def dfs(node):
        if node in passing:
            return True
        if node in passed:
            return False
        
        passing.add(node)

        for neighbor in graph.get(node, []):
            if dfs(neighbor):
                return True
        
        passing.remove(node)
        passed.add(node)

        return False
    
    for node in graph:
        if node not in passed:
            if dfs(node):
                return True
    
    return False
