import pandas as pd

cities = [
    ('Huelva', 'ES', 5.2),
    ('Cádiz', 'ES', 4.8),
    ('Zahora', 'ES', 4.9),
    ('Tarifa', 'ES', 4.5),
    ('Algeciras', 'ES', 4.6),
    ('Marbella', 'ES', 5.0),
    ('Motril', 'ES', 5.1),
    ('Águilas', 'ES', 5.3),
    ('Carboneras', 'ES', 5.2),
    ('Cartagena', 'ES', 5.0),
    ('Sagres', 'PT', 5.5),
    ('Portimão', 'PT', 5.8),
    ('Tavira', 'PT', 5.7),
    ('Faro', 'PT', 5.9),
    ('Tangier', 'MA', 4.8),
    ('Casablanca', 'MA', 4.9),
    ('Rabat', 'MA', 5.0),
    ('Essaouira', 'MA', 5.2),
    ('Safi', 'MA', 5.3),
    ('Agadir', 'MA', 6.1),
    ('Marrakech', 'MA', 6.0),
    ('Las Palmas', 'ES', 6.8),
    ('Los Cristianos', 'ES', 7.2),
    ('San Sebastian de la Gomera', 'ES', 7.1),
    ('Valverde', 'ES', 6.9),
    ('Santa Cruz de la Palma', 'ES', 7.0),
    ('Arrecife', 'ES', 7.1),
    ('Puerto del Rosario', 'ES', 7.0),
    ('Draguignan', 'FR', 2.5),
    ('La Spezia', 'IT', 2.3),
    ('Olbia', 'IT', 3.1),
    ('Cefalù', 'IT', 3.4),
    ('München', 'DE', 1.8),
]

df = pd.DataFrame(cities, columns=['City', 'Country', 'Historical_Sunshine_Jan'])
df.to_excel('cities.xlsx', index=False, engine='openpyxl')
print('✅ cities.xlsx file created successfully!')
