# Avaliação em Design de Filtros Analógicos

## 📋 Resumo

Este projeto implementa o design completo de dois filtros analógicos, incluindo:

- Cálculo teórico da ordem e parâmetros
- Função de transferência
- Análise de estabilidade (Root Locus)
- Diagramas de Bode
- Projeto de circuitos eletrônicos com amplificadores operacionais
- Validação por simulação

## 📊 Questão 1: Filtro Passa-Baixas

### Especificações

- Frequência de passagem (fp): **6004 Hz**
- Frequência de corte (fs): **6504 Hz** (fp + 500 Hz)
- Atenuação máxima na banda passante (Ap): **1 dB**
- Atenuação na banda de corte (As): **8 dB**

### Método

- Aproximação de **Butterworth** (resposta plana na banda passante)
- Topologia de circuito: **Sallen-Key** em cascata

## 📊 Questão 2: Filtro Passa-Banda

### Especificações

- Frequência inferior (f1): **2020 Hz**
- Frequência superior (f2): **6004 Hz**
- Frequência central (f0): **~3467 Hz** (média geométrica)
- Largura de banda: **3984 Hz**
- Atenuação máxima na banda passante (Ap): **1 dB**
- Atenuação na banda de corte (As): **8 dB**

### Método

- Aproximação de **Butterworth Passa-Banda**
- Transformação de protótipo passa-baixas
- Implementação: cascata HP + LP ou seções ressonantes

## 📁 Estrutura do Projeto

```
avaliacao_filtros/
├── README.md                   # Este arquivo
├── RESUMO_AVALIACAO.txt        # Resumo detalhado da avaliação
├── requirements.txt            # Dependências do projeto
├── teste_sistema.py            # Script para testar instalação
├── utils.py                    # Funções auxiliares (Bode, Root Locus, etc.)
├── circuitos.py                # Cálculo de componentes eletrônicos
├── filtro_passa_baixas.py      # Questão 1 - Implementação completa
├── filtro_passa_banda.py       # Questão 2 - Implementação completa
└── [gráficos gerados]          # .png files com resultados
```

## 🚀 Como Executar

### Executar Avaliação Completa (Recomendado)

```bash
bash executar_avaliacao.sh
```

### 1. Instalar Dependências

```bash
cd ../avaliacao_filtros
pip install numpy scipy matplotlib control
```

### 2. Testar Instalação

```bash
python teste_sistema.py
```

### 3. Executar Filtro Passa-Baixas (Questão 1)

```bash
python filtro_passa_baixas.py
```

**Saídas geradas:**

- Cálculos detalhados no terminal
- `pb_bode.png` - Diagrama de Bode
- `pb_root_locus.png` - Lugar das raízes

### 4. Executar Filtro Passa-Banda (Questão 2)

```bash
python filtro_passa_banda.py
```

**Saídas geradas:**

- Cálculos detalhados no terminal
- `pb2_bode.png` - Diagrama de Bode
- `pb2_root_locus.png` - Lugar das raízes

## 🔧 Dependências

- **Python** 3.7+
- **NumPy** - Cálculos numéricos
- **SciPy** - Funções de processamento de sinais
- **Matplotlib** - Geração de gráficos
- **Control** - Análise de sistemas de controle

## 📚 Conceitos Aplicados

- **Teoria de Filtros Analógicos**

  - Aproximação de Butterworth
  - Cálculo de ordem mínima
  - Transformações de frequência

- **Análise de Sistemas**

  - Função de transferência
  - Polos e zeros
  - Critério de estabilidade

- **Resposta em Frequência**

  - Diagrama de Bode
  - Atenuações em bandas específicas

- **Circuitos Eletrônicos**
  - Topologia Sallen-Key
  - Cálculo de componentes (R, C)
  - Amplificadores operacionais

Este projeto é **simples e direto**:

1. ✅ Usa aproximação de **Butterworth** (mais simples que Chebyshev)
2. ✅ Código organizado em módulos independentes
3. ✅ **Sem inputs interativos** - execução automática
4. ✅ Geração automática de gráficos de alta qualidade
5. ✅ Validação integrada no código
6. ✅ Documentação completa em português
7. ✅ Cálculos explícitos e bem comentados

## ⚠️ Observações

1. Os valores de componentes podem precisar ajuste para valores comerciais padrão
2. Análises consideram componentes ideais
3. Para implementação real, considerar tolerâncias e limitações práticas
