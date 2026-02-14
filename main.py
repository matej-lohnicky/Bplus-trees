from typing import TextIO
from tree_impl import Tree, Node, InnerNode, Leaf, MAX_KEYS

arity = MAX_KEYS + 1

def make_graphviz(node: Node, i: int, dot_file: TextIO) -> None:
    dot_file.write('node{} [label = "'.format(i))
    
    if isinstance(node, Leaf):
        for idx, key in enumerate(node.keys):
            dot_file.write("<f{}> |{}| ".format(idx, key))
        dot_file.write('<f{}>"];\n'.format(len(node.keys)))
        
        # value nodes
        for idx in range(len(node.keys)):
            value_node_id = 'value_{}_{}'.format(i, idx)
            dot_file.write('{} [label="{}",shape=box];\n'.format(value_node_id, node.values[idx]))
            dot_file.write('"node{}":f{} -> {};\n'.format(i, idx, value_node_id))
    else:
        for key in enumerate(node.keys):
            dot_file.write("<f{}> |{}| ".format(key[0], key[1]))
        dot_file.write('<f{}>"];\n'.format(len(node.keys)))

    if isinstance(node, InnerNode):
        for child in enumerate(node.children):
            make_graphviz(child[1], (i + 1) * arity + child[0], dot_file)

        for j in range(len(node.children)):
            value = (i + 1) * arity + j
            dot_file.write('"node{}":f{} -> "node{}"\n'.format(i, j, value))


def make_graph(tree: Tree, filename: str) -> None:
    try:
        with open(filename, 'w') as dot_file:
            dot_file.write("digraph BTree {\n")
            dot_file.write("node [shape = record];\n")
            make_graphviz(tree.root, 0, dot_file)
            dot_file.write("}\n")
        print("Vykresleny B-strom najdete v souboru", filename)
    except Exception as e:
        print("Ve vykreslovani nastala chyba", e)


if __name__ == '__main__':
    tree = Tree()
    for i in range(5):
        for j in range(4):
            x = 10 * i + j
            val = str(x) + "val"
            tree.insert(x, val)
            make_graph(tree, "btree_result.dot")
            assert tree.search(x) == val
            input()
