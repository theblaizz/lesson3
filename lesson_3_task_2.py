from smartphone import Smartphone

catalog = [
    Smartphone("iphone", "11", "+79998887766"),
    Smartphone("iphone", "12", "+79108001101"),
    Smartphone("samsung", "s25 ultra", "+79779092525")
]

for smartphone in catalog:
    print(f"{smartphone.brend} - {smartphone.model} - {smartphone.namber}")