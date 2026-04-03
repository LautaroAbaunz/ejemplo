print("Esto es un ejemplo!!!")

pregunta=input("esto es un ejemplo? (1) si  (2) no ")
while not pregunta.isdigit() or pregunta != "1" and pregunta!="2":
    pregunta=input("esto es un ejemplo? (1) si  (2) no ")
if pregunta =="1":
    print("Correcto esto es un ejemplo")
elif pregunta == "2":
    print("ERROR esto es solo un ejemplo escrito")
