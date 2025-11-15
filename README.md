# 📐 Integração por Frações Parciais

Programa em Python que resolve **integrais de funções racionais** usando o método de **decomposição em frações parciais**.

## 🎯 O que o programa faz

Calcula integrais do tipo:

```
∫ (Ax + B) / [denominador] dx
```

Onde o denominador pode ter **fatores lineares** e/ou **quadráticos**, **distintos** ou **repetidos**.

---

## 📋 Requisitos do Projeto

### 1️⃣ **Representação Computacional Escolhida**

As **funções racionais** são representadas através de:

#### **Estruturas de Dados:**
- **Listas de coeficientes** para polinômios
  - Exemplo: `[2, 3, 1]` representa `2 + 3x + x²`
  - Ordem: `[a₀, a₁, a₂, ...]` para `a₀ + a₁x + a₂x² + ...`

- **Tuplas para fatores do denominador**
  - Fator linear `(a, b)` representa `ax + b`
  - Fator quadrático `(a, b, c)` representa `ax² + bx + c`

- **Objetos simbólicos** (`symbolic.py`)
  - Classes `Expression`, `Fraction`, `Log`, `ArcTan` para representação simbólica
  - Facilita exibição de resultados analíticos

#### **Exemplo Prático:**
Para a integral `∫ (2x + 1) / [(x - 1)(x - 2)] dx`:
```python
numerador = [1, 2]              # 2x + 1 → [B, A]
denominador = [(1, -1), (1, -2)] # (x-1)(x-2) → fatores lineares
```

---

### 2️⃣ **Principais Algoritmos e Estruturas de Dados**

#### **Classe `Polynomial` (polynomial.py)**
- **Operações:** soma, subtração, multiplicação, divisão, potenciação
- **Métodos:**
  - `evaluate(x)`: Avalia polinômio usando **método de Horner** (eficiente)
  - `derivative()`: Calcula derivada
  - `integrate()`: Calcula integral
  - `from_roots()`: Constrói polinômio a partir das raízes

#### **Classe `FractionDecomposer` (fraction_decomposition.py)**
- **Algoritmo principal:** Decomposição em frações parciais
  1. **Identificação automática do tipo** de denominador:
     - Fatores lineares distintos
     - Fatores lineares repetidos
     - Fatores quadráticos irredutíveis
     - Fatores quadráticos repetidos
  
  2. **Método de resolução:**
     - **Heaviside (Cover-up)** para fatores lineares distintos
     - **Coeficientes indeterminados** para casos gerais
     - Resolução de sistemas lineares via **eliminação gaussiana**

#### **Classe `Integrator` (integrator.py)**
- **Integra cada termo** da decomposição
- **Casos tratados:**
  - `A/(ax + b)` → `(A/a)·ln|ax + b|`
  - `A/(ax + b)^n` → fórmula de potência
  - `(Ax + B)/(ax² + bx + c)` → combinação de `ln` e `arctan`
  - Fatores quadráticos repetidos (integral complexa)

#### **Sistema Linear (polynomial.py)**
- Função `solve_linear_system()`: **Eliminação gaussiana com pivotamento parcial**
- Usado para encontrar coeficientes das frações parciais

---

### 3️⃣ **Apresentação dos Resultados**

O programa **calcula** as integrais e **compara com resultados teóricos** quando possível:

#### **Saída do Programa:**
```
======================================================================
∫ (2x + 1) / [(x - 1)(x - 2)] dx
======================================================================
Tipo identificado: Fatores Lineares Distintos

Decomposição em frações parciais:
   3.00/(x - 1)
   -1.00/(x - 2)

✅ Resultado da integral:
   3.00·ln|x - 1| - 1.00·ln|x - 2| + C
======================================================================
```

#### **Comparação com Teoria:**
- **Resultado simbólico:** Expressões com `ln`, `arctan`, potências
- **Verificação:** Os coeficientes podem ser validados manualmente
- **Precisão:** Valores numéricos com 3-4 dígitos significativos

---

### 4️⃣ **Limitações e Melhorias**

#### **Limitações Atuais:**
1. **Entrada manual de fatores:** Usuário precisa fatorar o denominador
2. **Apenas numeradores lineares:** Suporta `Ax + B` (não `Ax² + Bx + C`)
3. **Fatores quadráticos repetidos:** Integração simplificada (não completa)
4. **Sem simplificação algébrica:** Resultados não são automaticamente simplificados
5. **Ausência de validação rigorosa:** Não verifica se fatores quadráticos são irredutíveis

#### **Melhorias Possíveis:**
1. **Parser de expressões:** Aceitar integrais como string
   - Exemplo: `"(2x+1)/((x-1)(x-2))"`
   - Usar bibliotecas como `sympy` ou criar parser próprio

2. **Fatoração automática:** Implementar algoritmos de fatoração
   - Raízes racionais (Teorema das Raízes Racionais)
   - Método de Ruffini
   - Fórmula de Bhaskara para quadráticas

3. **Divisão de polinômios:** Quando grau do numerador ≥ grau do denominador
   - Aplicar divisão euclidiana antes da decomposição

4. **Integração completa de quadráticas repetidas:**
   - Fórmulas de redução recursivas
   - Completar quadrado e substituições trigonométricas

5. **Simplificação de resultados:**
   - Combinar logaritmos: `ln|a| - ln|b| = ln|a/b|`
   - Simplificar coeficientes racionais

6. **Interface gráfica (GUI):**
   - Visualização da decomposição passo a passo
   - Gráficos das funções originais e primitivas

7. **Validação numérica:**
   - Derivar o resultado e comparar com integrando original
   - Calcular integrais definidas e comparar com métodos numéricos

8. **Exportação de resultados:**
   - LaTeX para documentos acadêmicos
   - Wolfram Alpha / SymPy para verificação

---

## 🚀 Como Usar

### **Modo Automático (Recomendado)**
```bash
python main.py
```
- Escolha **opção 2** (Modo Automático)
- Digite numerador e fatores do denominador
- O programa **identifica o tipo automaticamente**

### **Modo Manual**
- Escolha **opção 1** e selecione o tipo (1, 2, 3 ou 4)

### **Exemplos de Entrada:**

#### Exemplo 1: Fatores Lineares Distintos
```
Numerador: A=2, B=1  →  2x + 1
Fatores: (x-1), (x-2)
Resultado: 3·ln|x-1| - ln|x-2| + C
```

#### Exemplo 2: Fator Quadrático
```
Numerador: A=3, B=2  →  3x + 2
Fator: x² + 4x + 5
Resultado: 1.5·ln|x²+4x+5| + arctan(...) + C
```

---

## 📁 Estrutura dos Arquivos

```
fractions_parciais/
├── main.py                     # Interface principal (modo manual/automático)
├── fraction_decomposition.py   # Decomposição em frações parciais
├── integrator.py               # Integração de cada termo
├── polynomial.py               # Operações com polinômios
├── symbolic.py                 # Representação simbólica de expressões
├── meus_exemplos.py           # Exemplos de teste
└── README.md                   # Esta documentação
```

---

## 🧮 Fundamentação Teórica

### **Teorema da Decomposição em Frações Parciais:**
Toda função racional própria `P(x)/Q(x)` pode ser decomposta em soma de frações simples, onde `Q(x)` é fatorado em fatores lineares e quadráticos.

### **Tipos de Decomposição:**

| Tipo | Denominador | Decomposição |
|------|-------------|--------------|
| **Tipo 1** | `(x - a)(x - b)` | `A/(x-a) + B/(x-b)` |
| **Tipo 2** | `ax² + bx + c` (irredutível) | `(Ax + B)/(ax²+bx+c)` |
| **Tipo 3** | `(x - a)^n` | `A₁/(x-a) + A₂/(x-a)² + ... + Aₙ/(x-a)^n` |
| **Tipo 4** | `(ax² + bx + c)^n` | `(A₁x+B₁)/(ax²+bx+c) + ... + (Aₙx+Bₙ)/(ax²+bx+c)^n` |

---

## 👨‍💻 Autor
**Bruno** - Projeto de Cálculo II (Novembro 2024)

---

## 📚 Referências
- **Cálculo** - James Stewart (Integrais de Funções Racionais)
- **Métodos Numéricos** - Algoritmos de resolução de sistemas lineares
- **Álgebra Computacional** - Manipulação simbólica de expressões
