from conexao import conectar

nome = input("Digite o nome a incluir: ")

con = conectar()
cursor = con.cursor

cursor.execute("SELECT * FROM nomes WHERE nomes = %s", (nome))
resultado = cursor.fetchone()

if resultado:
    print("Este nome já existe.")
else:
    cursor.execute("INSERT INTO nomes (nome) VALUES  (%s)", (nome))
    con.comit()
    print("Nome inserido com sucesso!")
    
cursor.close()
con.close()