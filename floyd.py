import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph() #Directed ovvero orientato

# Costruisco un grafo con elementi di tipo (u v weight)

lista_archi = [(0, 1, 2), (0, 4, 4), (3, 0, 8),
               (1, 2, 3), (2, 4, 4), (2, 3, 5),
               (4, 3, 7)]

G.add_weighted_edges_from(lista_archi)

fw = nx.floyd_warshall(G)

for a, b in fw.items():
    print(a)
    print(dict(b))



pos = nx.planar_layout(G)
nx.draw(G, pos, with_labels=True)
labels = nx.get_edge_attributes(G, "weight")
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.show()
#plt.savefig("floyd.png")
