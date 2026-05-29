
import networkx as nx

g=nx.Graph()
g.add_edge('Student','Course')
g.add_edge('Course','Professor')
g.add_edge('Professor','Department')

print('Nodes:',list(g.nodes()))
print('Relations:',list(g.edges()))
