from address import Address
from mailing import Mailing

address = Address("11111", "Ростов-на-Дону","просп.Ленина" , "90/1", "1")
Address1 = Address("11111", "Ростов-на-Дону","Врубовая" , "32", "1")
Address2 = Address("11111", "Ростов-на-Дону","Аксаковская" , "15", "15")

mailing = Mailing(Address1, Address2, 1000, "111122")

print(mailing)