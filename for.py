alunos = ["miguel", "marcos","enrico","caio", "igor", "arthur"]

for aluno in alunos:
    if(alunos == "marcos"):
        print("--pulando--")
        continue

    print(aluno)

print("\n--- --- ---\n")

for a2 in alunos:
    if (a2 == "caio"):
        print("--encerrando--")
        break

    print(a2)