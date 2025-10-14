from smartphone import Smartphone

catalog = [
    smartphone("iphone", "11", "+79998887766"),
    smartphone("iphone", "17 pro", "+79180001101"),
    smartphone("samsung", "s25 ultra", "+79779092525")
]

for smartphone in catalog:
    print(f"{smartphone.brend} - {smartphone.model} - {smartphone.namber}")