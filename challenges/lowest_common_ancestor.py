from data_structures.node import Node


def lowest_common_ancestor(
    root: Node | None,
    value1: int,
    value2: int,
) -> int:

    if value1 < root.get_value() and value2 < root.get_value():
        return lowest_common_ancestor(root.get_left_child(), value1, value2)
    
    elif value1 > root.get_value() and value2 > root.get_value():
        return lowest_common_ancestor(root.get_right_child(), value1, value2)
    
    else:
        return root.get_value()