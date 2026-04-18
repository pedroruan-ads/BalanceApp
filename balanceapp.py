"""
BalanceApp - Aplicativo de Saúde e Fitness
Autor: Pedro
Curso: Análise e Desenvolvimento de Sistemas
Descrição: Sistema CLI para acompanhamento de IMC, treinos e calorias diárias.
"""

import os


# ──────────────────────────────────────────────
#  UTILITÁRIOS
# ──────────────────────────────────────────────

def limpar():
    """Limpa o terminal."""
    os.system('cls' if os.name == 'nt' else 'clear')


def cabecalho(titulo):
    """Exibe um cabeçalho padronizado."""
    print("=" * 40)
    print(f"  {titulo}")
    print("=" * 40)


# ──────────────────────────────────────────────
#  FUNCIONALIDADES
# ──────────────────────────────────────────────

def calcular_imc():
    """Calcula o Índice de Massa Corporal do usuário."""
    cabecalho("CALCULADORA DE IMC")
    try:
        peso = float(input("Digite seu peso (kg): "))
        altura = float(input("Digite sua altura (m): "))
        imc = peso / (altura ** 2)

        print(f"\nSeu IMC é: {imc:.2f} Kg/m²")

        if imc < 18.5:
            print("Status: Abaixo do peso.")
        elif imc <= 24.9:
            print("Status: Peso normal. ✓")
        elif imc <= 29.9:
            print("Status: Sobrepeso.")
        else:
            print("Status: Obesidade.")

    except ValueError:
        print("\nErro: Use números e ponto (.) em vez de vírgula. Ex: 1.75")


def consultar_treino():
    """Exibe a ficha de treino selecionada pelo usuário."""
    cabecalho("TREINO DE HOJE")
    print("[1] Peito e Tríceps")
    print("[2] Costas e Bíceps")
    print("[3] Pernas")
    print("[4] Ombros")
    print("[5] Glúteos")

    treino = input("\nDigite o número do treino desejado: ")
    limpar()

    fichas = {
        '1': {
            'nome': 'PEITO E TRÍCEPS',
            'exercicios': [
                ("Supino Reto",             "4 x 8-10"),
                ("Supino Inclinado",         "3 x 8-10"),
                ("Crossover (Polia)",        "3 x 10"),
                ("Tríceps Testa",            "3 x 10"),
                ("Tríceps Pulley (Corda)",   "4 x 10"),
                ("Mergulho no Banco",        "3 x Máximo"),
            ]
        },
        '2': {
            'nome': 'COSTAS E BÍCEPS',
            'exercicios': [
                ("Puxada Alta",         "4 x 10"),
                ("Pulldown",            "3 x 12"),
                ("Remada Unilateral",   "3 x 10"),
                ("Rosca Martelo",       "3 x 10"),
                ("Rosca Scott",         "4 x 10"),
                ("Rosca Inclinada",     "3 x 12"),
            ]
        },
        '3': {
            'nome': 'PERNAS',
            'exercicios': [
                ("Agachamento Livre",   "4 x 10"),
                ("Leg Press 45",        "3 x 12"),
                ("Stiff",               "3 x 10"),
                ("Cadeira Extensora",   "3 x 12"),
                ("Cadeira Flexora",     "4 x 10"),
            ]
        },
        '4': {
            'nome': 'OMBROS',
            'exercicios': [
                ("Desenvolvimento Halteres",     "4 x 10"),
                ("Elevação Lateral",             "4 x 12"),
                ("Elevação Frontal",             "3 x 10"),
                ("Crucifixo Inverso (Voador)",   "3 x 12"),
            ]
        },
        '5': {
            'nome': 'GLÚTEOS',
            'exercicios': [
                ("Elevação Pélvica",     "4 x 10"),
                ("Agachamento Búlgaro",  "3 x 10"),
                ("Stiff",               "3 x 12"),
                ("Agachamento Sumô",    "3 x 12"),
            ]
        },
    }

    if treino in fichas:
        ficha = fichas[treino]
        cabecalho(f"FICHA: {ficha['nome']}")
        for i, (exercicio, series) in enumerate(ficha['exercicios'], start=1):
            print(f"{i}. {exercicio}: {series}")
    else:
        print("Opção de treino inválida.")


def calcular_calorias():
    """Calcula a Taxa Metabólica Basal usando a fórmula de Mifflin-St Jeor."""
    cabecalho("CALCULADORA DE CALORIAS DIÁRIAS")
    try:
        peso = float(input("Digite seu peso (kg): "))
        altura = float(input("Digite sua altura (cm): "))
        idade = int(input("Digite sua idade: "))
        sexo = input("Digite seu sexo (M/F): ").upper()

        if sexo == 'M':
            calorias = 10 * peso + 6.25 * altura - 5 * idade + 5
        elif sexo == 'F':
            calorias = 10 * peso + 6.25 * altura - 5 * idade - 161
        else:
            print("Sexo inválido. Use M ou F.")
            return

        print(f"\nSua Taxa Metabólica Basal (TMB): {calorias:.0f} kcal/dia")
        print("Nota: Este valor representa o gasto calórico em repouso total.")

    except ValueError:
        print("\nErro: Insira valores numéricos válidos.")


# ──────────────────────────────────────────────
#  FLUXO PRINCIPAL
# ──────────────────────────────────────────────

def menu(nome):
    """Exibe o menu principal e retorna a opção escolhida."""
    limpar()
    print(f"Olá, {nome}! O que vamos fazer hoje?")
    print("-" * 40)
    print(" [1] Calcular IMC")
    print(" [2] Consultar Treino de Hoje")
    print(" [3] Calculadora de Calorias Diárias")
    print("-" * 40)
    return input("Digite o número da opção desejada: ")


def login():
    """Realiza o login do usuário."""
    limpar()
    cabecalho("BEM-VINDO AO BALANCEAPP")
    nome = input("Usuário [CPF/Nome]: ")
    senha = input("Senha [Data de Nascimento]: ")
    return nome


def main():
    """Função principal — ponto de entrada do programa."""
    nome = login()
    continuar = True

    while continuar:
        opcao = menu(nome)
        limpar()

        if opcao == '1':
            calcular_imc()
        elif opcao == '2':
            consultar_treino()
        elif opcao == '3':
            calcular_calorias()
        else:
            print("Opção inválida. Tente novamente.")

        print("\n" + "=" * 40)
        resp = input("Deseja voltar ao menu? [Sim/Não]: ")
        continuar = resp.strip().lower() == 'sim'

    limpar()
    print(f"Obrigado por usar o BalanceApp, {nome}. Até a próxima!")


if __name__ == "__main__":
    main()
