from data_structures.node import Node


def tree_height(root: Node | None) -> int:
    if root is None:
        return -1
    
    height_left = tree_height(root.left)
    height_right = tree_height(root.right)

    return 1 + max(height_left, height_right)
