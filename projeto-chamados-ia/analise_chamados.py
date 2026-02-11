import csv

chamados = []

with open('chamados.csv', 'r', encoding='utf-8') as arquivo:
    leitor = csv.DictReader(arquivo)
    for linha in leitor:
        chamados.append(linha)

total = len(chamados)

# Contagem por área (lógica tipo SQL GROUP BY)
areas = {}
for c in chamados:
    area = c['area']
    areas[area] = areas.get(area, 0) + 1

# Simulação de IA generativa
texto = f"""
Resumo dos Chamados
-------------------
Total de chamados: {total}

Distribuição por área:
"""

for area, qtd in areas.items():
    texto += f"- {area}: {qtd}\n"

texto += """

Possíveis ações sugeridas:
- Hardware: verificar cabos, energia e drivers
- Software: limpar cache e reiniciar aplicação
- Acesso: validar usuário no AD e reset de senha
"""

print(texto)
