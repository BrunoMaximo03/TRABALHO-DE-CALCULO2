"""
📝 SEUS EXEMPLOS PERSONALIZADOS
================================
Modifique este arquivo para testar suas próprias integrais!
"""

from fraction_decomposition import FractionDecomposer
from integrator import Integrator


def resolver_integral(titulo, numerador, denominador):
    """Função auxiliar para resolver e exibir uma integral"""
    print(f"\n{'='*70}")
    print(f"📌 {titulo}")
    print(f"{'='*70}")
    
    decomposer = FractionDecomposer(numerador, denominador)
    
    # Mostrar tipo
    tipo = decomposer.identificar_tipo()
    print(f"Tipo identificado: {tipo}")
    
    # Decompor
    fracoes = decomposer.decompor()
    print(f"\n🔹 Decomposição em frações parciais:")
    for i, fracao in enumerate(fracoes, 1):
        print(f"   Termo {i}: {fracao}")
    
    # Integrar
    integrator = Integrator()
    resultado = integrator.integrar_fracoes(fracoes)
    
    print(f"\n✅ Resultado da integral:")
    print(f"   ∫ = {resultado} + C")
    print()


# ============================================================================
# MODIFIQUE AQUI COM SEUS EXEMPLOS!
# ============================================================================

print("\n" + "🧮 " * 35)
print("   SEUS EXEMPLOS PERSONALIZADOS DE INTEGRAÇÃO POR FRAÇÕES PARCIAIS")
print("🧮 " * 35 + "\n")

# ----------------------------------------------------------------------------
# EXEMPLO 1: Fatores Lineares Distintos
# ----------------------------------------------------------------------------
# Formato: ∫ (Ax + B) / [(x - x₁)(x - x₂)] dx
#
# Numerador: [B, A] para Ax + B
# Fator linear: (1, -x₁) para (x - x₁)
# Fator linear: (1, x₁) para (x + x₁)

resolver_integral(
    titulo="Exemplo 1: ∫ (2x + 1) / [(x - 1)(x - 2)] dx",
    numerador=[1, 2],           # 2x + 1
    denominador=[(1, -1), (1, -2)]  # (x-1)(x-2)
)

# ADICIONE SEU EXEMPLO AQUI:
# resolver_integral(
#     titulo="∫ (___x + ___) / [(x - ___)(x - ___)] dx",
#     numerador=[___, ___],
#     denominador=[(1, -___), (1, -___)]
# )


# ----------------------------------------------------------------------------
# EXEMPLO 2: Fator Quadrático Irredutível
# ----------------------------------------------------------------------------
# Formato: ∫ (Ax + B) / (ax² + bx + c) dx
#
# Numerador: [B, A] para Ax + B
# Fator quadrático: (a, b, c) para ax² + bx + c

resolver_integral(
    titulo="Exemplo 2: ∫ (3x + 2) / (x² + 4x + 5) dx",
    numerador=[2, 3],      # 3x + 2
    denominador=[(1, 4, 5)]    # x² + 4x + 5
)

# ADICIONE SEU EXEMPLO AQUI:
# resolver_integral(
#     titulo="∫ (___x + ___) / (___x² + ___x + ___) dx",
#     numerador=[___, ___],
#     denominador=[(1, ___, ___)]
# )


# ----------------------------------------------------------------------------
# EXEMPLO 3: Fatores Lineares Repetidos
# ----------------------------------------------------------------------------
# Formato: ∫ (Ax + B) / (x - a)ⁿ dx
#
# Numerador: [B, A] para Ax + B
# Repetir o fator n vezes: [(1, -a), (1, -a), ...] para (x-a)ⁿ

resolver_integral(
    titulo="Exemplo 3: ∫ (2x + 3) / (x - 1)² dx",
    numerador=[3, 2],            # 2x + 3
    denominador=[(1, -1), (1, -1)]   # (x-1)²
)

# ADICIONE SEU EXEMPLO AQUI (com potência 2):
# resolver_integral(
#     titulo="∫ (___x + ___) / (x + ___)² dx",
#     numerador=[___, ___],
#     denominador=[(1, ___), (1, ___)]
# )

# Para potência 3, repita 3 vezes:
# denominador=[(1, ___), (1, ___), (1, ___)]


# ----------------------------------------------------------------------------
# EXEMPLO 4: Fatores Quadráticos Repetidos
# ----------------------------------------------------------------------------
# Formato: ∫ (Ax + B) / (ax² + bx + c)ⁿ dx
#
# Numerador: [B, A] para Ax + B
# Repetir o fator n vezes: [(a, b, c), (a, b, c), ...] para (ax²+bx+c)ⁿ

resolver_integral(
    titulo="Exemplo 4: ∫ (2x + 1) / (x² + 1)² dx",
    numerador=[1, 2],                # 2x + 1
    denominador=[(1, 0, 1), (1, 0, 1)]   # (x²+1)²
)

# ADICIONE SEU EXEMPLO AQUI:
# resolver_integral(
#     titulo="∫ (___x + ___) / (___x² + ___x + ___)² dx",
#     numerador=[___, ___],
#     denominador=[(1, ___, ___), (1, ___, ___)]
# )


# ============================================================================
# EXEMPLOS ADICIONAIS - MISTOS
# ============================================================================

print("\n" + "=" * 70)
print("📚 EXEMPLOS ADICIONAIS")
print("=" * 70)

# Exemplo com x + 1
resolver_integral(
    titulo="∫ (x + 1) / (x² + 1) dx",
    numerador=[1, 1],      # x + 1
    denominador=[(1, 0, 1)]    # x² + 1
)

# Exemplo com fatores negativos
resolver_integral(
    titulo="∫ (3x - 5) / [(x + 2)(x - 3)] dx",
    numerador=[-5, 3],         # 3x - 5
    denominador=[(1, 2), (1, -3)]  # (x+2)(x-3)
)

# Exemplo com x + 3 no numerador
resolver_integral(
    titulo="∫ (x + 3) / (x² + 1)² dx",
    numerador=[3, 1],              # x + 3
    denominador=[(1, 0, 1), (1, 0, 1)] # (x²+1)²
)


# ============================================================================
# RESUMO DE FORMATAÇÃO
# ============================================================================

print("\n" + "=" * 70)
print("📋 RESUMO RÁPIDO - Como formatar seus exemplos")
print("=" * 70)
print("""
NUMERADOR:
  - Para Ax + B → use [B, A]
  - Exemplos:
    * 2x + 1   → [1, 2]
    * 3x - 5   → [-5, 3]
    * x + 3    → [3, 1]
    * -x + 2   → [2, -1]

DENOMINADOR (Fatores Lineares):
  - Para (x - a) → use (1, -a)
  - Para (x + a) → use (1, a)
  - Exemplos:
    * (x - 1)    → (1, -1)
    * (x + 2)    → (1, 2)
    * (x - 3)    → (1, -3)
    * (2x + 4)   → (2, 4)

DENOMINADOR (Fatores Quadráticos):
  - Para ax² + bx + c → use (a, b, c)
  - Exemplos:
    * x² + 1       → (1, 0, 1)
    * x² + 4x + 5  → (1, 4, 5)
    * 2x² - x + 3  → (2, -1, 3)

FATORES REPETIDOS:
  - Para (x - 1)²    → [(1, -1), (1, -1)]
  - Para (x + 2)³    → [(1, 2), (1, 2), (1, 2)]
  - Para (x² + 1)²   → [(1, 0, 1), (1, 0, 1)]
""")

print("=" * 70)
print("✅ Pronto! Modifique os exemplos acima e execute novamente.")
print("   Comando: python meus_exemplos.py")
print("=" * 70)
