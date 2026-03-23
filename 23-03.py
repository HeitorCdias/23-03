import csv


# EXERCÍCIO 5
"""
with open('turma.csv', 'w', newline='', encoding='utf-8') as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow(['nome', 'nota1', 'nota2'])
    
    for i in range(3):
        nome = input("Nome do aluno: ")
        nota1 = input("Nota 1: ")
        nota2 = input("Nota 2: ")
        writer.writerow([nome, nota1, nota2])

print("\nArquivo turma.csv criado!\n")
"""

# EXERCÍCIO 6
"""
print("Leitura do arquivo notas.csv:\n")

with open('notas.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    
    for linha in leitor:
        nome = linha['nome']
        n1 = float(linha['nota1'])
        n2 = float(linha['nota2'])
        n3 = float(linha['nota3'])
        
        media = (n1 + n2 + n3) / 3
        
        if media >= 6:
            situacao = "Aprovado"
        else:
            situacao = "Reprovado"
        
        print(f"{nome} – Média: {media:.2f} – {situacao}")

"""
# EXERCÍCIO 7
"""
with open('notas.csv', 'r', encoding='utf-8') as entrada, \
     open('notas_com_media.csv', 'w', newline='', encoding='utf-8') as saida:
    
    leitor = csv.DictReader(entrada)
    campos = leitor.fieldnames + ['media']
    
    writer = csv.DictWriter(saida, fieldnames=campos)
    writer.writeheader()
    
    for linha in leitor:
        n1 = float(linha['nota1'])
        n2 = float(linha['nota2'])
        n3 = float(linha['nota3'])
        
        media = (n1 + n2 + n3) / 3
        linha['media'] = round(media, 2)
        
        writer.writerow(linha)

print("\nArquivo notas_com_media.csv criado!\n")
"""

# EXERCÍCIO 8
"""
with open('notas.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    
    with open('aprovados.csv', 'w', newline='', encoding='utf-8') as aprovados, \
         open('reprovados.csv', 'w', newline='', encoding='utf-8') as reprovados:
        
        campos = ['nome', 'media', 'situacao']
        
        writer_ap = csv.DictWriter(aprovados, fieldnames=campos)
        writer_rep = csv.DictWriter(reprovados, fieldnames=campos)
        
        writer_ap.writeheader()
        writer_rep.writeheader()
        
        for linha in leitor:
            nome = linha['nome']
            n1 = float(linha['nota1'])
            n2 = float(linha['nota2'])
            n3 = float(linha['nota3'])
            
            media = (n1 + n2 + n3) / 3
            
            if media >= 6:
                writer_ap.writerow({
                    'nome': nome,
                    'media': round(media, 2),
                    'situacao': 'Aprovado'
                })
            else:
                writer_rep.writerow({
                    'nome': nome,
                    'media': round(media, 2),
                    'situacao': 'Reprovado'
                })

print("Arquivos aprovados.csv e reprovados.csv criados!")
"""