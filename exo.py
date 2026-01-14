infoByNames = {
    "LEMESLE":{"name":"Antoine","birthMonth":12,"age":19},
    "SIMON":{"name":"Antoine","birthMonth":5,"age":19},
    "LAGRANGE":{"name":"Augustin","birthMonth":5,"age":19},
    "COURAULT":{"name":"Edouard","birthMonth":3,"age":20},
    "TURCAS":{"name":"Henri","birthMonth":10,"age":19},
    "MEURIEL":{"name":"Hugo","birthMonth":8,"age":19},
    "DUSSAUD":{"name":"Jean-Marc","birthMonth":11,"age":25},
    "ALANDJI":{"name":"Kelvya","birthMonth":5,"age":18},
    "BRUEL":{"name":"Mathis","birthMonth":6,"age":19},
    "LEFORT":{"name":"Maxime","birthMonth":2,"age":19},
    "DURAND":{"name":"Rémi","birthMonth":6,"age":20},
    "ABDOULKADER HOUMED":{"name":"Ridwan","birthMonth":11,"age":19},
    "LETORT":{"name":"Sébastien","birthMonth":6,"age":20},
    "BARRAUD":{"name":"Teddy","birthMonth":6,"age":19}
               }
 
MonthByNames = {}
ageByNames = {}
import datetime
 
Axel = {
        "name":"Axel",
        "surname":"BULLET",
        "birthMonth":9,
        "age":27
        }

infoByNames[Axel["surname"]] = {
    "name": Axel["name"],
    "birthMonth": Axel["birthMonth"],
    "age": Axel["age"]
}
 
GroupByAgeMonth = {}
today = datetime.date.today()
current_month = today.month

# Regroupement par (âge réel, mois) et trié par âge puis mois
for surname, eleve in infoByNames.items():
    birth_month = eleve["birthMonth"]
    age = eleve.get("age", 0)
    real_age = age if birth_month <= current_month else age - 1
    name = f"{eleve['name']} {surname}"
    key = (real_age, birth_month)
    GroupByAgeMonth.setdefault(key, []).append(name)

print("regroupement par âge et mois (tri: âge asc, mois asc) :")
for (a, m) in sorted(GroupByAgeMonth.keys()):
    print("Age", a, "ans - mois", m, ":", GroupByAgeMonth[(a, m)])