"""Historical Eras Classifier."""
from dataclasses import dataclass

@dataclass
class Era:
    name:str; start:int; end:int; description:str
    @property
    def duration(self): return self.end-self.start
    def contains(self,year): return self.start<=year<self.end

ERAS=[
 Era("Prehistory",-100000,-3000,"Before written records; Stone, Bronze, Iron Ages"),
 Era("Ancient History",-3000,476,"First civilizations to fall of Western Rome"),
 Era("Middle Ages",476,1453,"Feudal Europe, Islamic Golden Age, Mongol Empire"),
 Era("Early Modern",1453,1789,"Renaissance, exploration, printing, Reformation"),
 Era("Modern History (long 19th c.)",1789,1914,"Revolutions, industrialisation, empires"),
 Era("Contemporary History",1914,2100,"World wars, Cold War, digital age"),
]

SUB_PERIODS=[
 ("Bronze Age",-3300,-1200),("Iron Age",-1200,-500),
 ("Classical Antiquity",-500,476),("Early Middle Ages",476,1000),
 ("High Middle Ages",1000,1300),("Renaissance",1300,1600),
 ("Age of Exploration",1400,1600),("Industrial Revolution",1760,1840),
 ("Victorian Era",1837,1901),("Cold War",1947,1991),
]

def classify(year):
    for era in ERAS:
        if era.contains(year): return era
    return None

def sub_periods_for(year):
    return [name for name,s,e in SUB_PERIODS if s<=year<e]

def era_at_boundary(year):
    return [e.name for e in ERAS if e.start==year or e.end==year]

def years_until_next_era(year):
    era=classify(year)
    return (era.end-year) if era else None

def describe_year(year):
    era=classify(year)
    subs=sub_periods_for(year)
    label=f"{abs(year)} BC" if year<0 else f"AD {year}"
    return f"{label}: {era.name if era else 'Unknown'}"+(f" ({', '.join(subs)})" if subs else "")

def main():
    print("="*64); print("HISTORICAL ERAS CLASSIFIER"); print("="*64)
    for e in ERAS:
        print(f"  {e.name:34} {e.start:>7} to {e.end:<6} ({e.duration} yrs)")
        print(f"      {e.description}")
    print("\nClassifying sample years:")
    for year in [-2500,-44,800,1500,1850,1969,2026]:
        print(" ",describe_year(year))
    print("\nSub-periods overlapping AD 1500:",sub_periods_for(1500))
    print("Years from AD 1400 to next era:",years_until_next_era(1400))
    longest=max(ERAS[1:],key=lambda e:e.duration)  # exclude Prehistory
    print(f"Longest era after Prehistory: {longest.name} ({longest.duration} years)")
    print("\nEra transitions:")
    for e in ERAS[1:]: print(f"  {e.start}: {e.name} begins")

if __name__=="__main__":
    main()

def classify_many(years):
    """Classify a list of years, returning (year, era) pairs."""
    return [(y,classify(y).name if classify(y) else "Unknown") for y in years]

def famous_years():
    """Well-known years and their eras."""
    samples=[-776,476,1066,1492,1789,1914,1945,1969]
    return classify_many(samples)

def eras_summary():
    print("\n--- Famous Years by Era ---")
    for year,era in famous_years():
        label=f"{abs(year)} BC" if year<0 else str(year)
        print(f"  {label:>8}: {era}")
    print(f"  Sub-periods in AD 1850: {', '.join(sub_periods_for(1850))}")
    print(f"  Sub-periods in AD 1600: {', '.join(sub_periods_for(1600)) or 'none listed'}")
    print(f"  Years from 2026 to era end (2100 cap): {years_until_next_era(2026)}")

if __name__=="__main__":
    eras_summary()
