def has_cycle(graph: dict[str, list[str]]) -> bool:
    visitado = set()
    no_caminho = set()

    def dfs(node):
        
