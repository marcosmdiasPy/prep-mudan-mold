# Dados iniciais para popular o banco (só na primeira execução)

maquinas_iniciais = [
    {"nome": f"Máquina {i}", "molde_atual": f"Molde {i%5+1}"} for i in range(1, 33)
]

moldes_iniciais = [
    {"nome": f"Molde {i}", "tempo_padrao": 20, "problemas_comuns": "Vazamento, Desalinhamento"}
    for i in range(1, 6)
]

checklist_padrao = [
    "Verificar ferramentas",
    "Conferir molde destino",
    "Lubrificação e limpeza",
    "Testar sensores e aquecimento",
]
