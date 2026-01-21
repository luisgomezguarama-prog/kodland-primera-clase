meme_dict = {
            "CRINGE": "Algo excepcionalmente raro o vergonzoso",
            "LOL": "Una respuesta común a algo gracioso",
            "XD": "Algo que da risa"
            }

word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")
if word in meme_dict.keys():
    # ¿Qué debemos hacer si se encuentra la palabra?
    print("significado de", word)
    print(meme_dict[word])
else:
    # ¿Qué hacer si no se encuentra la palabra?
    print("Esta palabra aun no esta disponible")
    
