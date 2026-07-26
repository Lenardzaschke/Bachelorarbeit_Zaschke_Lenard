# Bachelorarbeit Zaschke Lenard – Rodelsimulator Bewegungssteuerungssystem

Python-Code zur Lastmodellierung und Antriebsauslegung aus der Bachelorarbeit
"Entwicklung eines Rodelsimulator Bewegungssteuerungssystem" .

## Inhalt

- `Momenten.ipynb` – berechnet den Neigungswinkelverlauf, die daraus
  resultierenden Momente auf Last- und Motorseite und exportiert einen
  Lastzyklus (`loadcycle_rodel.csv`) für das Siemens TIA Selection Tool
  (siehe Kap. 2.2.1 der Arbeit).
- `loadcycle_rodel.csv` – generierter Lastzyklus für die Servoantriebsauswahl.


## Ausführung

Benötigt Python 3 mit numpy, pandas, matplotlib, scipy.
