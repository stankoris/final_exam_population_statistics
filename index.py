import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures
from tabulate import tabulate
from scipy import stats



df = pd.read_csv('world_population.csv')

print('Broj redova:', len(df))
print('Broj kolona:', len(df.columns))

print(tabulate(df, headers='keys', tablefmt='grid'))

population_data = ['1970 Population', '1980 Population', '1990 Population',
                     '2000 Population', '2010 Population','2020 Population']

total_populations = {}
for col in population_data:
    total_populations[col] = df[col].sum()

years = [int(col.replace(' Population', '')) for col in population_data]
totals = [total_populations[col] for col in population_data]

plt.figure(figsize=(12, 6))
plt.plot(years, totals, 'o-', linewidth=3, markersize=8, color='blue')
plt.title('RAST SVETSKE POPULACIJE (1970-2020)')
plt.xlabel('Godina')
plt.ylabel('Ukupna populacija (milijardi)')
plt.grid(True, alpha=0.3)

for i, (year, total) in enumerate(zip(years, totals)):
    plt.annotate(f'{total/1e9:.1f}M', (year, total),
                textcoords="offset points", xytext=(0,10), ha='center')

plt.show()

# Na grafiku mozemo primetiti rast populacije koji se u 45 godina udvostrucuje.


# Estimacija parametra raspodele
for col in population_data:
    year = col.split()[0]
    mean = df[col].mean()
    median = df[col].median()
    variance = df[col].var()
    print(f"Populacija {year}: Sredina={mean:.2f}, Medijana={median:.2f}, Varijansa={variance:.2f}\n")

# Na osnovu ovih podataka mozemo da primetimo kako postoji znacajna razlika tokom godina izmedju sredisnje vrednosti i realnih vrednosti populacije.
# Na primer u populaciji 2020 godina vidimo da je sredina jednaka 33.501.070. Sto znaci da je to broj ljudi koji bi ziveo u jednoj drzavi,
# kada bi se ukupna populacija podelila na jednake delove.

# Dalje mozemo primetiti da je medijana 5.493.074. Sta ovo znaci? Znaci da tacno polovina drzava na svetu ima manju populaciju od ovog broja, a polovina vecu.

# I na kraju mozemo primetiti da je varijansa ogromna, sto znaci da je razlika izmedju populacije u razlicitim drzavama ogromna.

max_population = df['2020 Population'].idxmax()
drzava_max = df.loc[max_population]
print(f"Država sa najvecom populacijom: {drzava_max['Country/Territory']} - {drzava_max['2020 Population']:,}\n")

min_population = df['2020 Population'].idxmin()
drzava_min = df.loc[min_population]
print(f"Država sa najmanjom populacijom: {drzava_min['Country/Territory']} - {drzava_min['2020 Population']:,}")

# Prikaz grafa
drzave = [drzava_max['Country/Territory'], drzava_min['Country/Territory']]
populacije = [drzava_max['2020 Population'], drzava_min['2020 Population']]

plt.figure(figsize=(6, 4))
bars = plt.bar(drzave, populacije, color=['blue', 'red'], alpha=0.8)
plt.title('Poređenje populacija', fontweight='bold')
plt.ylabel('Broj stanovnika', fontweight='bold')
plt.xticks(rotation=45)

for bar in bars:
    height = bar.get_height()
    plt.text(bar.get_x() + bar.get_width()/2., height + height*0.01,
             f'{height:,}', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()

df_sorted = df.sort_values('2022 Population', ascending=False)

labels = list(df_sorted['Country/Territory'])
sizes = list(df_sorted['2022 Population'])

plt.figure(figsize=(10, 8))
plt.pie(sizes, autopct='%1.1f%%', startangle=90)

# plt.figure(figsize=(20, 16))
# plt.pie(sizes, labels=labels, autopct='%1.1f%%', startangle=90)

plt.title('Udeo u svetskoj populaciji')
plt.axis('equal')
plt.show()

# Bezuslovna verovatnoća
world_growth_ratio = (df["Growth Rate"] > 1.02).mean()

europe = df[df["Continent"] == "Europe"]
growth_ratio_europe = (europe["Growth Rate"] > 1.02).mean()

asia = df[df["Continent"] == "Asia"]
growth_ratio_asia = (asia["Growth Rate"] > 1.02).mean()

africa = df[df["Continent"] == "Africa"]
growth_ratio_africa = (africa["Growth Rate"] > 1.02).mean()

n_america = df[df["Continent"] == "North America"]
growth_ratio_n_america = (n_america["Growth Rate"] > 1.02).mean()

s_america = df[df["Continent"] == "South America"]
growth_ratio_s_america = (s_america["Growth Rate"] > 1.02).mean()

australia = df[df["Continent"] == "Oceania"]
growth_ratio_australia = (australia["Growth Rate"] > 1.02).mean()

print(f"P(rast > 1.02 | Svet)  = {world_growth_ratio*100:.2f}%")
print(f"P(rast > 1.02 | Evropa) = {growth_ratio_europe*100:.2f}%")
print(f"P(rast > 1.02 | Azija) = {growth_ratio_asia*100:.2f}%")
print(f"P(rast > 1.02 | Afrika) = {growth_ratio_africa*100:.2f}%")
print(f"P(rast > 1.02 | Severna Amerika) = {growth_ratio_n_america*100:.2f}%")
print(f"P(rast > 1.02 | Juzna Amerika) = {growth_ratio_s_america*100:.2f}%")
print(f"P(rast > 1.02 | Australija i okeanija) = {growth_ratio_australia*100:.2f}%")
print()

# Ovde mozemo da vidimo koliko zemalja ima rast populacije na godisnjem nivou veci od 2 posto zasnovano na kom kontinentu se nalaze
# Interesantno je da Severna Amerika nema ni jednu drzavu koja ima rast veci od 2 posto na godisnjem nivou,
# dok cak 61 posto Africkih drzava ima poras od 2 posto godisnje

continents = [
    "Europe", "Asia", "Africa",
    "North America", "South America", "Oceania"
]

probabilities = [
    growth_ratio_europe * 100,
    growth_ratio_asia * 100,
    growth_ratio_africa * 100,
    growth_ratio_n_america * 100,
    growth_ratio_s_america * 100,
    growth_ratio_australia * 100
]

plt.figure(figsize=(10,6))
plt.bar(continents, probabilities, color="skyblue", edgecolor="black")

plt.title("Procenat država koje imaju rast populacije veći od 2% godišnje po kontinentima", fontsize=14)
plt.ylabel("Verovatnoća (%)", fontsize=12)
plt.xlabel("Kontinent", fontsize=12)
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.xticks(rotation=25)
plt.tight_layout()
plt.show()

# Kovarijansa i korelacija

cov = df["Area (km²)"].cov(df["2020 Population"])
corr = df["Area (km²)"].corr(df["2020 Population"])

print(f"Kovarijansa (površina vs populacija): {cov:.2e}")
print(f"Korelacija (površina vs populacija) : {corr:.3f}")
print()

# Po poredjenju populacije sa povrsinom mozemo da vidimo da velike drzave cesto imaju puno ljudi.

cov_density = df["Area (km²)"].cov(df["Density (per km²)"])
corr_density = df["Area (km²)"].corr(df["Density (per km²)"])

print(f"Kovarijansa (površina vs gustina): {cov_density:.2e}")
print(f"Korelacija (površina vs gustina): {corr_density:.3f}")
print()

# Sa druge strane kada proveravamo povrsinu prema gustini naseljenosti,
# vidimo da velicina drzave skoro ne utice na to koliko ljudi zivi po kilometru kvadratnom

prosecna_gustina = df["Density (per km²)"].mean()
print(f"Prosečna gustina naseljenosti po državi: {prosecna_gustina:.2f} ljudi/km²")
print()

print(df[["Country/Territory","Area (km²)","Density (per km²)", "2020 Population"]].sort_values(by="Density (per km²)", ascending=False))

# Interval poverenja

pop2020 = df["2020 Population"]
conf_int = stats.t.interval(
    0.95,
    len(pop2020)-1,
    loc=np.mean(pop2020),
    scale=stats.sem(pop2020)
)
print(f"Sigurni smo 95% da je prosečna populacija za 2020-u godinu: {conf_int[0]:,.0f} - {conf_int[1]:,.0f} ljudi")

# Testiranje hipoteze

t_stat, p_value = stats.ttest_1samp(df["Growth Rate"], 1.0)

mean_growth = df["Growth Rate"].mean()

print("t-stat =", t_stat)
print("p-vrednost =", p_value)
print()
print("Prosečan Growth Rate =", mean_growth)
print()

if p_value < 0.05:
    print("Odbacujemo H₀: prosečan rast se značajno razlikuje od 1.0")
    if mean_growth > 1.0:
        print("Populacija u proseku RASTE.")
    else:
        print("Populacija u proseku OPADA.")
else:
    print("Ne odbacujemo H₀: nema značajne razlike od 1.0")


    # T-stat nam pokazuje da je prosecan rast poprilicno veci od 1.0 i p-vrednost nam pokazuje da
    # razlika nije slucajna, sto znaci da je populacija u konstantnom porastu

    
# Linearna regresija
X = np.array(years).reshape(-1, 1)
Y = np.array(totals)

model = LinearRegression()
model.fit(X, Y)

target_year = 2070
predicted_population = model.predict(np.array([[target_year]]))[0]

future_years = np.array(range(1970, 2070)).reshape(-1, 1)
future_predictions = model.predict(future_years)
plt.plot(future_years, future_predictions, '--',
         color='red', alpha=0.7, label='Predikcija')

plt.scatter([target_year], [predicted_population], color='blue', s=100,
           marker='.', label=f'2070: {predicted_population/1e9:.1f} milijardi')

plt.annotate(f'2070\n{predicted_population/1e9:.1f}M',
             xy=(target_year, predicted_population),
             xytext=(target_year, predicted_population * 0.9),
             ha='center', fontweight='bold', fontsize=12)

plt.title('PREDIKCIJA SVETSKE POPULACIJE ZA 2070. GODINU')
plt.xlabel('Godina')
plt.ylabel('Populacija (milijardi)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}M'))
plt.show()

# Linearna regresija pretpostavlja konstantan rast populacije

#Polinomska regresija

X = np.array(years).reshape(-1, 1)
Y = np.array(totals)

poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

model = LinearRegression()
model.fit(X_poly, Y)

target_year = 2070
predicted_population = model.predict(poly.transform([[target_year]]))[0]

future_years = np.array(range(1970, 2070)).reshape(-1, 1)
future_predictions = model.predict(poly.transform(future_years))

plt.plot(future_years, future_predictions, '--', color='red', alpha=0.7, label='Predikcija')

plt.scatter([target_year], [predicted_population], color='blue', s=100,
           marker='.', label=f'2070: {predicted_population/1e9:.1f} milijardi')

plt.annotate(f'2070\n{predicted_population/1e9:.1f}M',
             xy=(target_year, predicted_population),
             xytext=(target_year, predicted_population * 0.9),
             ha='center', fontweight='bold', fontsize=12)

plt.title('PREDIKCIJA SVETSKE POPULACIJE ZA 2070. GODINU (Polinomska regresija)')
plt.xlabel('Godina')
plt.ylabel('Populacija (milijardi)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x/1e9:.1f}M'))
plt.show()

# Polinomska regresija koja prikazuje ubrzanje rasta tokom vremena

# Ukupna svetska populacija se udvostrucila.

# Velika razlika izmedju sredine i medijane populacije pokazuje da mali broj veoma naseljenih zemalja (poput Kine i Indije) znacajno utice na globalne proseke.

# Vise od polovine africkih drzava belezi izuzetno visok rast stanovnistva, dok Evropa i Severna Amerika imaju minimalan ili cak negativan rast stanovnistva
# sto ukazuje na demografske razlike medju kontinentima.

# Korelacija izmedju povrsine i broja stanovnika pokazuje da vece zemlje cesto imaju vise ljudi, ali ne uvek vecu gustinu.
# Gustina naseljenosti gotovo da nije povezana s povrsinom, sto znači da velicina teritorije ne odredjuje koliko je zemlja naseljena.

# Svetska populacija se u proseku znacajno povecava.

# Sprovedena analiza pokazuje da je svetska populacija u poslednjih 50 godina dozivela snazan rast uz izrazene regionalne razlike.

# Rezultati potvrdjuju da je rast populacije globalni, ali neujednacen, koji ce se u buducnosti najverovatnije usporavati u razvijenim
# a ubrzavati u nerazvijenim regionima sveta.