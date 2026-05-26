#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo Gerador de Relatório
Responsável por gerar relatórios em PDF
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak, Image
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from typing import List, Dict
import os

class ReportGenerator:
    """Gerador de Relatórios em PDF"""
    
    def __init__(self):
        """Inicializar gerador"""
        self.cor_principal = HexColor('#1a5f7a')
        self.cor_secundaria = HexColor('#2ecc71')
        self.cor_social = HexColor('#3498db')
        self.cor_governanca = HexColor('#e74c3c')
        self.cor_texto = HexColor('#2c3e50')
    
    def gerar_pdf_premium(self, empresa_nome: str, temas: List[Dict], 
                         arquivo_matriz: str, arquivo_saida: str):
        """
        Gerar PDF premium
        
        Args:
            empresa_nome (str): Nome da empresa
            temas (list): Lista de temas
            arquivo_matriz (str): Caminho da imagem da matriz
            arquivo_saida (str): Caminho do arquivo de saída
        """
        doc = SimpleDocTemplate(
            arquivo_saida,
            pagesize=A4,
            rightMargin=1.5*cm,
            leftMargin=1.5*cm,
            topMargin=1.5*cm,
            bottomMargin=1.5*cm
        )
        
        story = []
        styles = self._criar_estilos()
        
        # Capa
        story.extend(self._gerar_capa(empresa_nome, styles))
        story.append(PageBreak())
        
        # Resumo Executivo
        story.extend(self._gerar_resumo_executivo(temas, styles))
        story.append(PageBreak())
        
        # Matriz Visual
        story.extend(self._gerar_secao_matriz(arquivo_matriz, styles))
        story.append(PageBreak())
        
        # Temas Críticos
        story.extend(self._gerar_temas_criticos(temas, styles))
        story.append(PageBreak())
        
        # Quadrantes
        story.extend(self._gerar_quadrantes(temas, styles))
        story.append(PageBreak())
        
        # Conclusão
        story.extend(self._gerar_conclusao(empresa_nome, styles))
        
        # Gerar PDF
        doc.build(story)
    
    def _criar_estilos(self):
        """Criar estilos personalizados"""
        styles = getSampleStyleSheet()
        
        styles.add(ParagraphStyle(
            name='TituloPrincipal',
            parent=styles['Heading1'],
            fontSize=28,
            textColor=self.cor_principal,
            spaceAfter=6,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        ))
        
        styles.add(ParagraphStyle(
            name='Subtitulo',
            parent=styles['Normal'],
            fontSize=14,
            textColor=self.cor_texto,
            spaceAfter=12,
            alignment=TA_CENTER,
            fontName='Helvetica'
        ))
        
        styles.add(ParagraphStyle(
            name='Heading1Custom',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=self.cor_principal,
            spaceAfter=8,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        ))
        
        styles.add(ParagraphStyle(
            name='CorpoTexto',
            parent=styles['Normal'],
            fontSize=11,
            textColor=self.cor_texto,
            alignment=TA_JUSTIFY,
            spaceAfter=8,
            leading=14
        ))
        
        return styles
    
    def _gerar_capa(self, empresa_nome: str, styles):
        """Gerar capa"""
        story = []
        
        story.append(Spacer(1, 2*cm))
        
        titulo = Paragraph("MATRIZ DE MATERIALIDADE ESG", styles['TituloPrincipal'])
        story.append(titulo)
        
        subtitulo = Paragraph(
            "Análise de Temas Materiais para Sustentabilidade e Governança",
            styles['Subtitulo']
        )
        story.append(subtitulo)
        
        story.append(Spacer(1, 1*cm))
        
        empresa = Paragraph(
            f"<b>{empresa_nome}</b>",
            ParagraphStyle(
                name='Empresa',
                parent=styles['Normal'],
                fontSize=18,
                textColor=self.cor_principal,
                alignment=TA_CENTER,
                fontName='Helvetica-Bold'
            )
        )
        story.append(empresa)
        
        story.append(Spacer(1, 2*cm))
        
        from datetime import datetime
        data = datetime.now().strftime("%B de %Y")
        data_para = Paragraph(
            f"<i>{data}</i>",
            ParagraphStyle(
                name='Data',
                parent=styles['Normal'],
                fontSize=11,
                textColor=self.cor_texto,
                alignment=TA_CENTER,
                fontName='Helvetica-Oblique'
            )
        )
        story.append(data_para)
        
        return story
    
    def _gerar_resumo_executivo(self, temas: List[Dict], styles):
        """Gerar resumo executivo"""
        story = []
        
        titulo = Paragraph("RESUMO EXECUTIVO", styles['Heading1Custom'])
        story.append(titulo)
        
        # Estatísticas
        total = len(temas)
        criticos = len([t for t in temas if t['quadrante'] == 'Crítica'])
        aumentar = len([t for t in temas if t['quadrante'] == 'Aumentar'])
        
        # Contar por categoria
        categorias = {}
        for t in temas:
            cat = t['categoria']
            categorias[cat] = categorias.get(cat, 0) + 1
        
        texto = f"""
        A <b>Matriz de Materialidade</b> mapeia os temas de <b>Ambiental (E), Social (S) e Governança (G)</b> 
        com maior impacto no desempenho empresarial.
        <br/><br/>
        <b>Total de Temas Identificados: {total}</b>
        <br/><br/>
        <b>Distribuição por Categoria:</b><br/>
        """
        
        for cat, count in sorted(categorias.items()):
            pct = (count / total) * 100
            texto += f"• {cat}: {count} temas ({pct:.0f}%)<br/>"
        
        texto += f"""
        <br/>
        <b>Temas de Prioridade Crítica: {criticos}</b><br/>
        <b>Temas para Aumentar Esforços: {aumentar}</b>
        """
        
        story.append(Paragraph(texto, styles['CorpoTexto']))
        story.append(Spacer(1, 0.5*cm))
        
        return story
    
    def _gerar_secao_matriz(self, arquivo_matriz: str, styles):
        """Gerar seção com visualização da matriz"""
        story = []
        
        titulo = Paragraph("VISUALIZAÇÃO DA MATRIZ", styles['Heading1Custom'])
        story.append(titulo)
        
        texto = Paragraph(
            "A matriz posiciona os temas em um gráfico 2x2, onde o eixo X representa a "
            "<b>Importância para Stakeholders</b> e o eixo Y representa o <b>Impacto no Negócio</b>.",
            styles['CorpoTexto']
        )
        story.append(texto)
        story.append(Spacer(1, 0.3*cm))
        
        if os.path.exists(arquivo_matriz):
            img = Image(arquivo_matriz, width=6.5*inch, height=4.5*inch)
            story.append(img)
        
        return story
    
    def _gerar_temas_criticos(self, temas: List[Dict], styles):
        """Gerar seção de temas críticos"""
        story = []
        
        titulo = Paragraph("TEMAS DE PRIORIDADE CRÍTICA", styles['Heading1Custom'])
        story.append(titulo)
        
        criticos = [t for t in temas if t['quadrante'] == 'Crítica']
        
        for idx, tema in enumerate(criticos, 1):
            # Cor por categoria
            cores_cat = {
                'Ambiental': self.cor_secundaria,
                'Social': self.cor_social,
                'Governança': self.cor_governanca
            }
            cor = cores_cat.get(tema['categoria'], self.cor_principal)
            
            titulo_tema = Paragraph(
                f"<b>{idx}. {tema['tema']}</b>",
                ParagraphStyle(
                    name=f'TemaCritico{idx}',
                    parent=styles['Normal'],
                    fontSize=12,
                    textColor=cor,
                    fontName='Helvetica-Bold',
                    spaceAfter=4
                )
            )
            story.append(titulo_tema)
            
            info = Paragraph(
                f"<b>Categoria:</b> {tema['categoria']} | "
                f"<b>Impacto:</b> {tema['impacto_negocio']}/10 | "
                f"<b>Stakeholders:</b> {tema['importancia_stakeholders']}/10",
                ParagraphStyle(
                    name=f'InfoTema{idx}',
                    parent=styles['Normal'],
                    fontSize=10,
                    textColor=self.cor_texto,
                    fontName='Helvetica'
                )
            )
            story.append(info)
            story.append(Spacer(1, 0.2*cm))
        
        return story
    
    def _gerar_quadrantes(self, temas: List[Dict], styles):
        """Gerar análise dos quadrantes"""
        story = []
        
        titulo = Paragraph("ANÁLISE DOS QUADRANTES", styles['Heading1Custom'])
        story.append(titulo)
        
        quadrantes_info = {
            'Crítica': ('PRIORIDADE CRÍTICA', 'Manter & Aprofundar', self.cor_principal),
            'Aumentar': ('AUMENTAR ESFORÇOS', 'Engajar Stakeholders', self.cor_social),
            'Monitorar': ('MONITORAR', 'Acompanhar Riscos', self.cor_governanca),
            'Acompanhar': ('ACOMPANHAR', 'Temas Secundários', HexColor('#f39c12'))
        }
        
        for quad_key, (quad_nome, acao, cor) in quadrantes_info.items():
            temas_quad = [t for t in temas if t['quadrante'] == quad_key]
            
            if not temas_quad:
                continue
            
            titulo_quad = Paragraph(
                f"<b>{quad_nome}</b>",
                ParagraphStyle(
                    name=f'Quadrante{quad_key}',
                    parent=styles['Normal'],
                    fontSize=12,
                    textColor=cor,
                    fontName='Helvetica-Bold',
                    spaceAfter=4
                )
            )
            story.append(titulo_quad)
            
            info = Paragraph(
                f"<b>Ação:</b> {acao} | <b>Quantidade:</b> {len(temas_quad)} temas",
                ParagraphStyle(
                    name=f'InfoQuad{quad_key}',
                    parent=styles['Normal'],
                    fontSize=10,
                    textColor=self.cor_texto,
                    fontName='Helvetica',
                    spaceAfter=4
                )
            )
            story.append(info)
            
            # Listar temas
            temas_lista = "<br/>".join([f"• {t['tema']}" for t in temas_quad[:5]])
            if len(temas_quad) > 5:
                temas_lista += f"<br/>• ... e mais {len(temas_quad) - 5}"
            
            lista = Paragraph(
                temas_lista,
                ParagraphStyle(
                    name=f'ListaQuad{quad_key}',
                    parent=styles['Normal'],
                    fontSize=9,
                    textColor=self.cor_texto,
                    leftIndent=0.3*cm,
                    spaceAfter=8
                )
            )
            story.append(lista)
            story.append(Spacer(1, 0.3*cm))
        
        return story
    
    def _gerar_conclusao(self, empresa_nome: str, styles):
        """Gerar conclusão"""
        story = []
        
        titulo = Paragraph("CONCLUSÃO", styles['Heading1Custom'])
        story.append(titulo)
        
        texto = Paragraph(
            f"A <b>Matriz de Materialidade ESG da {empresa_nome}</b> apresenta uma oportunidade estratégica "
            "de liderança em sustentabilidade. A implementação desta matriz fortalecerá a posição competitiva "
            "da empresa e contribuirá para a sustentabilidade do setor.",
            styles['CorpoTexto']
        )
        story.append(texto)
        
        return story
