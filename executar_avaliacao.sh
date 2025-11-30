#!/bin/bash
# Script para executar a avaliação completa

echo "Avaliação de Filtros Analógicos"
echo "Matrícula: 20206004"
echo ""

# Ativar ambiente virtual se existir
if [ -d ".venv" ]; then
    echo "Ativando ambiente virtual..."
    source .venv/bin/activate
    echo ""
fi

# Verificar se as dependências estão instaladas
python3 teste_sistema.py
if [ $? -ne 0 ]; then
    echo ""
    echo "Erro: Dependências não instaladas."
    echo "Execute: pip install numpy scipy matplotlib control"
    exit 1
fi

echo ""
python3 filtro_passa_baixas.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Erro ao executar filtro passa-baixas!"
    exit 1
fi

echo ""
echo "Pressione Enter para continuar..."
read

echo ""
python3 filtro_passa_banda.py

if [ $? -ne 0 ]; then
    echo ""
    echo "Erro ao executar filtro passa-banda!"
    exit 1
fi

echo ""
echo "Arquivos gerados:"
echo "  - pb_bode.png (Bode do passa-baixas)"
echo "  - pb_root_locus.png (Root Locus do passa-baixas)"
echo "  - pb2_bode.png (Bode do passa-banda)"
echo "  - pb2_root_locus.png (Root Locus do passa-banda)"
echo ""
