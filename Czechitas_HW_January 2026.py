from abc import ABC, abstractmethod
from math import ceil


class Locality:
    def __init__(self, name, locality_coefficient):
        self.name = name
        self.locality_coefficient = locality_coefficient


class Property(ABC):
    def __init__(self, locality):
        self.locality = locality

    @abstractmethod
    def calculate_tax(self):
        pass

    @abstractmethod
    def __str__(self):
        pass


class Estate(Property):
   
    ESTATE_TYPES = {
        "land": ("Zemědělský pozemek", 0.85),
        "building site": ("Stavební pozemek", 9),
        "forrest": ("Les", 0.35),
        "garden": ("Zahrada", 2),
    }

    def __init__(self, locality, estate_type, area):
        super().__init__(locality)
        self.area = area

        
        estate_type_text = str(estate_type).strip().lower()
        self.estate_type_key = estate_type_text

        
        if estate_type_text in Estate.ESTATE_TYPES:
            self.estate_type_label = Estate.ESTATE_TYPES[estate_type_text][0]
            self.estate_type_coefficient = Estate.ESTATE_TYPES[estate_type_text][1]
        else:
            self.estate_type_label = "Neznámý typ pozemku"
            self.estate_type_coefficient = 0

    def calculate_tax(self):
        tax = self.area * self.estate_type_coefficient * self.locality.locality_coefficient
        return int(ceil(tax))

    def __str__(self):
        return (
            f"{self.estate_type_label}, lokalita {self.locality.name} "
            f"(koeficient {self.locality.locality_coefficient}), "
            f"{self.area} metrů čtverečních, daň {self.calculate_tax()} Kč."
        )


class Residence(Property):
    def __init__(self, locality, area, commercial):
        super().__init__(locality)
        self.area = area
        self.commercial = commercial

    def calculate_tax(self):
        tax = self.area * self.locality.locality_coefficient * 15
        if self.commercial:
            tax = tax * 2

        
        if float(tax).is_integer():
            return int(tax)
        return tax

    def __str__(self):
        if self.commercial:
            typ = "Komerční nemovitost"
        else:
            typ = "Bytová nemovitost"

        return (
            f"{typ}, lokalita {self.locality.name} "
            f"(koeficient {self.locality.locality_coefficient}), "
            f"{self.area} metrů čtverečních, daň {self.calculate_tax()} Kč."
        )


class TaxReport:
    def __init__(self, name):
        self.name = name
        self.property_list = []

    def add_property(self, prop):
        self.property_list.append(prop)

    def calculate_tax(self):
        total = 0
        for p in self.property_list:
            total = total + p.calculate_tax()
        return total


manetin = Locality("Manětín", 0.8)
brno = Locality("Brno", 3)

pozemek = Estate(manetin, "land", 900)        
dum = Residence(manetin, 120, False)          
kancelar = Residence(brno, 90, True)          

print(pozemek)
print(dum)
print(kancelar)

report = TaxReport("Jan Novák")
report.add_property(pozemek)
report.add_property(dum)
report.add_property(kancelar)

print(f"Celková daň ({report.name}): {report.calculate_tax()} Kč.")
