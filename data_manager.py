#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de Gerenciamento de Dados
Responsável por salvar e carregar dados em diferentes formatos
"""

import csv
import json
import os
from pathlib import Path

class DataManager:
    """Gerenciador de dados para Matriz de Materialidade"""
    
    def __init__(self, output_dir):
        """
        Inicializar gerenciador
        
        Args:
            output_dir (str): Diretório de saída
        """
        self.output_dir = output_dir
        Path(output_dir).mkdir(parents=True, exist_ok=True)
    
    def salvar_csv(self, dados, arquivo):
        """
        Salvar dados em CSV
        
        Args:
            dados (list): Lista de temas
            arquivo (str): Caminho do arquivo
        """
        if not dados:
            return
        
        # Preparar cabeçalhos
        headers = [
            'tema',
            'categoria',
            'impacto_negocio',
            'importancia_stakeholders',
            'frequencia',
            'risco',
            'quadrante'
        ]
        
        # Salvar
        with open(arquivo, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            
            for item in dados:
                row = {
                    'tema': item.get('tema', ''),
                    'categoria': item.get('categoria', ''),
                    'impacto_negocio': item.get('impacto_negocio', ''),
                    'importancia_stakeholders': item.get('importancia_stakeholders', ''),
                    'frequencia': item.get('frequencia', ''),
                    'risco': item.get('risco', ''),
                    'quadrante': item.get('quadrante', '')
                }
                writer.writerow(row)
    
    def salvar_json(self, dados, arquivo):
        """
        Salvar dados em JSON
        
        Args:
            dados (list): Lista de temas
            arquivo (str): Caminho do arquivo
        """
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump(dados, f, ensure_ascii=False, indent=2)
    
    def salvar_markdown(self, dados, empresa_nome, arquivo):
        """
        Salvar relatório em Markdown
        
        Args:
            dados (list): Lista de temas
            empresa_nome (str): Nome da empresa
            arquivo (str): Caminho do arquivo
        """
        md = f"""# Matriz de Materialidade ESG - {empresa_nome}

## Resumo Executivo

Total de temas identificados: {len(dados)}

### Distribuição por Categoria

"""
        
        # Contar por categoria
        categorias = {}
        for item in dados:
            cat = item.get('categoria', 'Outro')
            categorias[cat] = categorias.get(cat, 0) + 1
        
        for cat, count in sorted(categorias.items()):
            pct = (count / len(dados)) * 100
            md += f"- **{cat}**: {count} temas ({pct:.0f}%)\n"
        
        md += "\n## Temas de Prioridade Crítica\n\n"
        
        # Temas críticos
        criticos = [d for d in dados if d.get('quadrante') == 'Crítica']
        for i, tema in enumerate(criticos, 1):
            md += f"### {i}. {tema.get('tema', '')}\n\n"
            md += f"- **Categoria**: {tema.get('categoria', '')}\n"
            md += f"- **Impacto no Negócio**: {tema.get('impacto_negocio', '')}/10\n"
            md += f"- **Importância para Stakeholders**: {tema.get('importancia_stakeholders', '')}/10\n"
            md += f"- **Frequência**: {tema.get('frequencia', '')}\n"
            md += f"- **Risco**: {tema.get('risco', '')}\n\n"
        
        md += "\n## Temas para Aumentar Esforços\n\n"
        
        # Temas para aumentar
        aumentar = [d for d in dados if d.get('quadrante') == 'Aumentar']
        for i, tema in enumerate(aumentar, 1):
            md += f"- {tema.get('tema', '')} ({tema.get('impacto_negocio', '')}/{tema.get('importancia_stakeholders', '')})\n"
        
        md += "\n## Temas para Acompanhar\n\n"
        
        # Temas para acompanhar
        acompanhar = [d for d in dados if d.get('quadrante') == 'Acompanhar']
        for i, tema in enumerate(acompanhar, 1):
            md += f"- {tema.get('tema', '')} ({tema.get('impacto_negocio', '')}/{tema.get('importancia_stakeholders', '')})\n"
        
        with open(arquivo, 'w', encoding='utf-8') as f:
            f.write(md)
    
    def carregar_json(self, arquivo):
        """
        Carregar dados de JSON
        
        Args:
            arquivo (str): Caminho do arquivo
            
        Returns:
            dict: Dados carregados
        """
        with open(arquivo, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def carregar_csv(self, arquivo):
        """
        Carregar dados de CSV
        
        Args:
            arquivo (str): Caminho do arquivo
            
        Returns:
            list: Lista de dicionários
        """
        dados = []
        with open(arquivo, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                # Converter valores numéricos
                row['impacto_negocio'] = float(row.get('impacto_negocio', 0))
                row['importancia_stakeholders'] = float(row.get('importancia_stakeholders', 0))
                dados.append(row)
        return dados
