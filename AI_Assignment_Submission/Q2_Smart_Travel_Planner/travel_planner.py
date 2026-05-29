
class SmartTrip:

    def __init__(self):
        self.locations={
            'Kerala':{'theme':'Nature','budget':18000},
            'Mysore':{'theme':'Heritage','budget':9000},
            'Pondicherry':{'theme':'Beach','budget':12000}
        }

    def suggest(self,money,interest):
        for place,data in self.locations.items():
            if data['budget']<=money and data['theme'].lower()==interest.lower():
                print(place,data)

trip=SmartTrip()
trip.suggest(20000,'Beach')
