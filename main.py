# dictionary
# CRUD
my_dict={
  "ism":"Shoxruh",
  "yosh":28,
  "tillar":["men","sen"]
}
print(my_dict)
print(my_dict["tillar"][1])
print(my_dict.get("Ism"))
print(my_dict.get("Ism","Bunday element yo'q"))


my_dict["ism"]="Vali"
my_dict.update({"ism":"toshmat", "yosh":26})
del my_dict["ism"]
# my_dict.clear()
print(my_dict.keys())
print(my_dict.values())
print(my_dict.items())



davlatlar={
  "O'zbekiston":"toshkent",
  "Italiya":"Rim"
}
for davlat in davlatlar:
  print(f"{davlat} ning poytaxti {davlatlar[davlat]}")