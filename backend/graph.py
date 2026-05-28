graph = {
    "nodes": [],
    "relationships": []
}


def add_node(node_id, node_type):

    graph["nodes"].append({
        "id": node_id,
        "type": node_type
    })


def add_relationship(from_node, to_node, relationship_type):

    graph["relationships"].append({
        "from": from_node,
        "to": to_node,
        "type": relationship_type
    })