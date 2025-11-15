"""
Projeto: Integração por Frações Parciais
Descrição: Programa que resolve integrais usando decomposição em frações parciais
Autor: Bruno
Data: Novembro 2024
"""

from polynomial import Polynomial
from fraction_decomposition import FractionDecomposer
from integrator import Integrator
from symbolic import Expression


def resolver_automatico(numerador, denominador):
    """
    Resolve integral automaticamente sem precisar escolher o tipo
    
    Args:
        numerador: lista [B, A] representando Ax + B
        denominador: lista de tuplas representando os fatores
    
    Returns:
        dict com tipo identificado, decomposição e resultado
    
    Exemplos:
        # Tipo 1: ∫ (2x + 1) / [(x - 1)(x - 2)] dx
        resolver_automatico([1, 2], [(1, -1), (1, -2)])
        
        # Tipo 2: ∫ (3x + 2) / (x² + 4x + 5) dx
        resolver_automatico([2, 3], [(1, 4, 5)])
        
        # Tipo 3: ∫ (2x + 3) / (x - 1)² dx
        resolver_automatico([3, 2], [(1, -1), (1, -1)])
        
        # Tipo 4: ∫ (2x + 1) / (x² + 1)² dx
        resolver_automatico([1, 2], [(1, 0, 1), (1, 0, 1)])
    """
    # Criar decompositor
    decomposer = FractionDecomposer(numerador, denominador)
    
    # Identificar tipo automaticamente
    tipo = decomposer.identificar_tipo()
    
    # Decompor em frações parciais
    fracoes = decomposer.decompor()
    
    # Integrar
    integrator = Integrator()
    resultado = integrator.integrar_fracoes(fracoes)
    
    return {
        'tipo': tipo,
        'decomposicao': fracoes,
        'integral': resultado + " + C"
    }


def main():
    print("=" * 80)
    print("INTEGRAÇÃO POR FRAÇÕES PARCIAIS")
    print("=" * 80)
    print()
    
    # Exemplos dos 4 tipos de integrais
    examples = [
        {
            "tipo": "Tipo 1: Fatores Lineares Distintos",
            "integral": "∫ (Ax + B) / [(x - x₁)(x - x₂)] dx",
            "numerador": [1, 2],  # x + 2
            "denominador_fatores": [(1, -1), (1, -3)],  # (x-1)(x-3)
            "exemplo": "(x + 2) / [(x - 1)(x - 3)]"
        },
        {
            "tipo": "Tipo 2: Fator Quadrático Irredutível",
            "integral": "∫ (Ax + B) / (ax² + bx + c) dx",
            "numerador": [2, 1],  # 2x + 1
            "denominador_fatores": [(1, 2, 5)],  # x² + 2x + 5
            "exemplo": "(2x + 1) / (x² + 2x + 5)"
        },
        {
            "tipo": "Tipo 3: Fatores Lineares Repetidos",
            "integral": "∫ (Ax + B) / [(x² + x₁)(x² + x₂)] dx",
            "numerador": [3, 5],  # 3x + 5
            "denominador_fatores": [(1, 2), (1, 2)],  # (x+2)²
            "exemplo": "(3x + 5) / (x + 2)²"
        },
        {
            "tipo": "Tipo 4: Fatores Quadráticos Repetidos",
            "integral": "∫ (Ax + B) / [(x² + x₁)(x² + x₂)] dx",
            "numerador": [1, 3],  # x + 3
            "denominador_fatores": [(1, 0, 1), (1, 0, 1)],  # (x²+1)²
            "exemplo": "(x + 3) / (x² + 1)²"
        }
    ]
    
    # Processar cada exemplo
    for i, ex in enumerate(examples, 1):
        print(f"\n{ex['tipo']}")
        print("-" * 80)
        print(f"Exemplo: {ex['exemplo']}")
        print()
        
        # Criar decompositor
        decomposer = FractionDecomposer(ex['numerador'], ex['denominador_fatores'])
        
        # Identificar tipo de fatoração
        tipo_denom = decomposer.identificar_tipo()
        print(f"Tipo de denominador identificado: {tipo_denom}")
        print()
        
        # Decompor em frações parciais
        print("Decomposição em frações parciais:")
        fracoes = decomposer.decompor()
        for fracao in fracoes:
            print(f"  {fracao}")
        print()
        
        # Integrar cada termo
        integrator = Integrator()
        print("Integração termo a termo:")
        resultado_integral = integrator.integrar_fracoes(fracoes)
        print(f"  {resultado_integral}")
        print()
        
        # Comparação com resultado teórico (quando possível)
        print("Resultado simbólico final:")
        print(f"  {resultado_integral} + C")
        print()
    
    # Menu interativo
    print("\n" + "=" * 80)
    print("MODO INTERATIVO")
    print("=" * 80)
    print("\nEscolha como deseja usar o programa:")
    print("1. Modo manual (você escolhe o tipo)")
    print("2. Modo automático (programa identifica o tipo)")
    print("3. Sair")
    
    escolha = input("\nOpção: ").strip()
    
    if escolha == '1':
        modo_interativo()
    elif escolha == '2':
        modo_automatico()
    elif escolha == '3':
        print("\nEncerrando programa. Até logo!")
    else:
        print("Opção inválida!")


def modo_interativo():
    """Permite ao usuário inserir suas próprias integrais"""
    while True:
        print("\n1. Resolver integral com fatores lineares distintos")
        print("2. Resolver integral com fator quadrático irredutível")
        print("3. Resolver integral com fatores lineares repetidos")
        print("4. Resolver integral com fatores quadráticos repetidos")
        print("5. Sair")
        
        escolha = input("\nEscolha uma opção (1-5): ").strip()
        
        if escolha == '5':
            print("\nEncerrando programa. Até logo!")
            break
        
        if escolha not in ['1', '2', '3', '4']:
            print("Opção inválida!")
            continue
        
        try:
            resolver_integral_customizada(int(escolha))
        except Exception as e:
            print(f"\nErro ao processar integral: {e}")
            print("Tente novamente com valores válidos.")


def modo_automatico():
    """
    Modo automático: usuário insere numerador e denominador,
    o programa identifica o tipo automaticamente
    """
    while True:
        print("\n" + "=" * 60)
        print("MODO AUTOMÁTICO - Digite os coeficientes")
        print("=" * 60)
        
        try:
            # Ler numerador
            print("\n📝 NUMERADOR (Ax + B):")
            print("   Exemplo: para 2x + 1, digite A=2 e B=1")
            A = float(input("   Coeficiente A (do termo x): "))
            B = float(input("   Coeficiente B (constante): "))
            numerador = [B, A]  # Ordem: [B, A] para Ax + B
            
            # Ler denominador
            print("\n📝 DENOMINADOR:")
            print("   Quantos fatores tem o denominador?")
            num_fatores = int(input("   Número de fatores: "))
            
            denominador_fatores = []
            for i in range(num_fatores):
                print(f"\n   Fator {i+1}:")
                print("   É linear (x + a) ou quadrático (x² + bx + c)?")
                print("   1 - Linear")
                print("   2 - Quadrático")
                tipo_fator = input("   Tipo: ").strip()
                
                if tipo_fator == '1':
                    # Fator linear: (x - raiz)
                    raiz = float(input("   Raiz do fator (para x-1, digite 1): "))
                    denominador_fatores.append((1, -raiz))
                elif tipo_fator == '2':
                    # Fator quadrático: ax² + bx + c
                    a = float(input("   Coeficiente a (de x²): "))
                    b = float(input("   Coeficiente b (de x): "))
                    c = float(input("   Coeficiente c (constante): "))
                    denominador_fatores.append((a, b, c))
                else:
                    print("   Tipo inválido! Use 1 ou 2")
                    continue
            
            # Resolver automaticamente
            print("\n🔄 Processando...")
            resultado = resolver_automatico(numerador, denominador_fatores)
            
            # Mostrar resultados
            print("\n" + "=" * 60)
            print("✅ RESULTADO")
            print("=" * 60)
            print(f"Tipo identificado: {resultado['tipo']}")
            print(f"\nDecomposição em frações parciais:")
            for fracao in resultado['decomposicao']:
                print(f"   {fracao}")
            print(f"\nResultado da integral:")
            print(f"   {resultado['integral']}")
            print("=" * 60)
            
        except Exception as e:
            print(f"\n❌ Erro: {e}")
            print("Tente novamente com valores válidos.")
        
        # Perguntar se quer continuar
        continuar = input("\nResolver outra integral? (s/n): ").strip().lower()
        if continuar != 's':
            print("\nEncerrando modo automático.")
            break


def resolver_integral_customizada(tipo):
    """Resolve uma integral customizada baseada no tipo escolhido"""
    print(f"\n--- Tipo {tipo} ---")
    
    # Ler numerador
    print("\nNumerador (Ax + B):")
    A = float(input("  Coeficiente A: "))
    B = float(input("  Coeficiente B: "))
    numerador = [B, A]  # Ordem correta: [B, A]
    
    # Ler denominador baseado no tipo
    denominador_fatores = []
    
    if tipo == 1:
        # Fatores lineares distintos: (x - x₁)(x - x₂)
        print("\nDenominador (x - x₁)(x - x₂):")
        x1 = float(input("  Valor de x₁: "))
        x2 = float(input("  Valor de x₂: "))
        denominador_fatores = [(1, -x1), (1, -x2)]
        
    elif tipo == 2:
        # Fator quadrático irredutível: ax² + bx + c
        print("\nDenominador (ax² + bx + c):")
        a = float(input("  Coeficiente a: "))
        b = float(input("  Coeficiente b: "))
        c = float(input("  Coeficiente c: "))
        denominador_fatores = [(a, b, c)]
        
    elif tipo == 3:
        # Fatores lineares repetidos: (x + x₁)^n
        print("\nDenominador (x - x₁)^n:")
        x1 = float(input("  Valor de x₁: "))
        n = int(input("  Multiplicidade n: "))
        denominador_fatores = [(1, -x1)] * n
        
    elif tipo == 4:
        # Fatores quadráticos repetidos: (ax² + bx + c)^n
        print("\nDenominador (ax² + bx + c)^n:")
        a = float(input("  Coeficiente a: "))
        b = float(input("  Coeficiente b: "))
        c = float(input("  Coeficiente c: "))
        n = int(input("  Multiplicidade n: "))
        denominador_fatores = [(a, b, c)] * n
    
    # Processar
    print("\nProcessando...")
    decomposer = FractionDecomposer(numerador, denominador_fatores)
    
    tipo_denom = decomposer.identificar_tipo()
    print(f"\nTipo identificado: {tipo_denom}")
    
    print("\nDecomposição:")
    fracoes = decomposer.decompor()
    for fracao in fracoes:
        print(f"  {fracao}")
    
    integrator = Integrator()
    resultado = integrator.integrar_fracoes(fracoes)
    
    print("\nResultado da integral:")
    print(f"  {resultado} + C")


if __name__ == "__main__":
    main()
