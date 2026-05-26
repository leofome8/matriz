#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo Visualizador
Responsável por gerar gráficos e visualizações
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import rcParams
import numpy as np
from typing import List, Dict

# Configurar matplotlib
rcParams['figure.dpi'] = 300
rcParams['savefig.dpi'] = 300
rcParams['font.family'] = 'DejaVu Sans'
rcParams['font.size'] = 9

class Visualizer:
    """Gerador de visualizações para Matriz de Materialidade"""
    
    def __init__(self):
        """Inicializar visualizador"""
        self.cores = {
            'Ambiental': '#2ecc71',
            'Social': '#3498db',
            'Governança': '#e74c3c'
        }
        
        self.cores_quadrantes = {
            'Crítica': '#f0f8f0',
            'Aumentar': '#f0f0f8',
            'Monitorar': '#f8f0f0',
            'Acompanhar': '#f8f8f0'
        }
    
    def gerar_matriz_2d(self, dados: List[Dict], arquivo_saida: str, titulo: str = "Matriz de Materialidade ESG"):
        """
        Gerar gráfico 2D da matriz
        
        Args:
            dados (list): Lista de temas
            arquivo_saida (str): Caminho do arquivo de saída
            titulo (str): Título do gráfico
        """
        fig, ax = plt.subplots(figsize=(14, 10))
        
        # Adicionar quadrantes com cores de fundo
        rect_critica = mpatches.Rectangle((8.5, 8.5), 1.5, 1.5, linewidth=2, 
                                         edgecolor='#27ae60', facecolor=self.cores_quadrantes['Crítica'], 
                                         alpha=0.3, linestyle='--')
        ax.add_patch(rect_critica)
        ax.text(9.25, 9.7, 'CRÍTICA\n(Manter)', ha='center', va='center', 
               fontsize=10, fontweight='bold', color='#27ae60')
        
        rect_aumentar = mpatches.Rectangle((5, 8.5), 3.5, 1.5, linewidth=2, 
                                          edgecolor='#2980b9', facecolor=self.cores_quadrantes['Aumentar'], 
                                          alpha=0.3, linestyle='--')
        ax.add_patch(rect_aumentar)
        ax.text(6.75, 9.7, 'AUMENTAR\nESFORÇOS', ha='center', va='center', 
               fontsize=10, fontweight='bold', color='#2980b9')
        
        rect_monitorar = mpatches.Rectangle((8.5, 5), 1.5, 3.5, linewidth=2, 
                                           edgecolor='#c0392b', facecolor=self.cores_quadrantes['Monitorar'], 
                                           alpha=0.3, linestyle='--')
        ax.add_patch(rect_monitorar)
        ax.text(9.25, 6.75, 'MONITORAR', ha='center', va='center', 
               fontsize=10, fontweight='bold', color='#c0392b')
        
        rect_acompanhar = mpatches.Rectangle((5, 5), 3.5, 3.5, linewidth=2, 
                                            edgecolor='#f39c12', facecolor=self.cores_quadrantes['Acompanhar'], 
                                            alpha=0.3, linestyle='--')
        ax.add_patch(rect_acompanhar)
        ax.text(6.75, 6.75, 'ACOMPANHAR', ha='center', va='center', 
               fontsize=10, fontweight='bold', color='#f39c12')
        
        # Plotar temas como bolhas
        for idx, tema in enumerate(dados):
            x = tema['importancia_stakeholders']
            y = tema['impacto_negocio']
            categoria = tema['categoria']
            
            # Tamanho baseado em frequência
            tamanho_map = {
                'Altíssima': 400,
                'Alta': 300,
                'Média-Alta': 250,
                'Média': 200,
                'Baixa-Média': 150,
                'Baixa': 100
            }
            tamanho = tamanho_map.get(tema.get('frequencia', 'Média'), 200)
            
            # Plotar
            ax.scatter(x, y, s=tamanho, c=self.cores.get(categoria, '#95a5a6'), 
                      alpha=0.6, edgecolors='black', linewidth=1.5, zorder=3)
            
            # Label
            ax.text(x, y, f"{idx + 1}", ha='center', va='center', 
                   fontsize=8, fontweight='bold', color='white', zorder=4)
        
        # Linhas de corte
        ax.axhline(y=8.5, color='gray', linestyle='--', linewidth=1.5, alpha=0.5, zorder=1)
        ax.axvline(x=8.5, color='gray', linestyle='--', linewidth=1.5, alpha=0.5, zorder=1)
        
        # Configurar eixos
        ax.set_xlim(5, 10)
        ax.set_ylim(5, 10)
        ax.set_xlabel('Importância para Stakeholders', fontsize=12, fontweight='bold')
        ax.set_ylabel('Impacto no Negócio', fontsize=12, fontweight='bold')
        ax.set_title(titulo, fontsize=14, fontweight='bold', pad=20)
        ax.grid(True, alpha=0.3, linestyle=':', zorder=0)
        
        # Legenda de categorias
        legend_elements = [
            mpatches.Patch(facecolor=self.cores['Ambiental'], edgecolor='black', label='Ambiental (E)'),
            mpatches.Patch(facecolor=self.cores['Social'], edgecolor='black', label='Social (S)'),
            mpatches.Patch(facecolor=self.cores['Governança'], edgecolor='black', label='Governança (G)'),
        ]
        
        leg1 = ax.legend(handles=legend_elements, loc='upper left', fontsize=10, 
                        title='Categorias ESG', title_fontsize=11, framealpha=0.95)
        ax.add_artist(leg1)
        
        # Legenda de tamanho
        size_legend = [
            plt.scatter([], [], s=400, c='gray', alpha=0.6, edgecolors='black', label='Altíssima'),
            plt.scatter([], [], s=300, c='gray', alpha=0.6, edgecolors='black', label='Alta'),
            plt.scatter([], [], s=200, c='gray', alpha=0.6, edgecolors='black', label='Média'),
            plt.scatter([], [], s=100, c='gray', alpha=0.6, edgecolors='black', label='Baixa'),
        ]
        ax.legend(handles=size_legend, loc='lower right', fontsize=9, 
                 title='Frequência', title_fontsize=10, framealpha=0.95)
        
        plt.tight_layout()
        plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
        plt.close()
    
    def gerar_lista_temas(self, dados: List[Dict], arquivo_saida: str, titulo: str = "Temas Materiais"):
        """
        Gerar lista visual de temas
        
        Args:
            dados (list): Lista de temas
            arquivo_saida (str): Caminho do arquivo de saída
            titulo (str): Título
        """
        fig, ax = plt.subplots(figsize=(14, 12))
        ax.axis('off')
        
        # Título
        ax.text(0.5, 0.98, titulo, ha='center', va='top', fontsize=14, fontweight='bold',
               transform=ax.transAxes)
        
        # Organizar por categoria
        categorias_ordem = ['Ambiental', 'Social', 'Governança']
        y_pos = 0.93
        
        for categoria in categorias_ordem:
            temas_cat = [d for d in dados if d['categoria'] == categoria]
            
            # Título da categoria
            ax.text(0.05, y_pos, f"{categoria.upper()}", fontsize=12, fontweight='bold',
                   color=self.cores.get(categoria, '#95a5a6'), transform=ax.transAxes)
            y_pos -= 0.03
            
            # Temas
            for idx, tema in enumerate(temas_cat, 1):
                tema_num = dados.index(tema) + 1
                tema_text = f"{tema_num}. {tema['tema']}"
                
                ax.text(0.05, y_pos, tema_text, fontsize=10, fontweight='bold',
                       transform=ax.transAxes)
                y_pos -= 0.025
                
                info_text = (f"  Impacto: {tema['impacto_negocio']}/10 | "
                           f"Stakeholders: {tema['importancia_stakeholders']}/10 | "
                           f"Frequência: {tema['frequencia']} | Risco: {tema['risco']}")
                
                ax.text(0.08, y_pos, info_text, fontsize=9, style='italic',
                       transform=ax.transAxes, color='#555555')
                y_pos -= 0.025
            
            y_pos -= 0.01
        
        plt.tight_layout()
        plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
        plt.close()
    
    def gerar_grafico_barras(self, dados: List[Dict], arquivo_saida: str):
        """
        Gerar gráfico de barras por categoria
        
        Args:
            dados (list): Lista de temas
            arquivo_saida (str): Caminho do arquivo de saída
        """
        # Contar por categoria
        categorias = {}
        for tema in dados:
            cat = tema['categoria']
            categorias[cat] = categorias.get(cat, 0) + 1
        
        fig, ax = plt.subplots(figsize=(10, 6))
        
        cats = list(categorias.keys())
        counts = list(categorias.values())
        cores_lista = [self.cores.get(cat, '#95a5a6') for cat in cats]
        
        bars = ax.bar(cats, counts, color=cores_lista, alpha=0.7, edgecolor='black', linewidth=2)
        
        # Adicionar valores nas barras
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontweight='bold')
        
        ax.set_ylabel('Quantidade de Temas', fontsize=12, fontweight='bold')
        ax.set_title('Distribuição de Temas por Categoria', fontsize=14, fontweight='bold')
        ax.grid(True, alpha=0.3, axis='y')
        
        plt.tight_layout()
        plt.savefig(arquivo_saida, dpi=300, bbox_inches='tight')
        plt.close()
