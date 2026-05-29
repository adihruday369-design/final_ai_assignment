
from pgmpy.models import DiscreteBayesianNetwork

model=DiscreteBayesianNetwork([
 ('Cloudy','Rain'),
 ('Rain','Umbrella')
])

print('Nodes:',model.nodes())
print('Edges:',model.edges())
