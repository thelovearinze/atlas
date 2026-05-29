graph = {
    "nodes": [],
    "relationships": []
}


def add_node(
    node_id,
    node_type,
    level=None,
    risk=None
):

    node = {
        "id": node_id,
        "type": node_type
    }

    if level is not None:

        node["level"] = level

    if risk is not None:

        node["risk"] = risk

    existing_node_ids = [
        existing_node["id"]
        for existing_node in graph["nodes"]
    ]

    if node_id not in existing_node_ids:

        graph["nodes"].append(node)


def add_relationship(
    from_node,
    to_node,
    relationship_type
):

    relationship = {
        "from": from_node,
        "to": to_node,
        "type": relationship_type
    }

    graph["relationships"].append(
        relationship
    )