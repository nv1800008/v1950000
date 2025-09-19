"""
Enhanced Synthesis Engine - VERSÃO CORRIGIDA PARA TEXTOS EXTENSOS
Sistema que força a IA a gerar análises de 30.000+ palavras
"""

import os
import json
import asyncio
from datetime import datetime
from typing import Dict, Any, Optional, List
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

class EnhancedSynthesisEngine:
    def __init__(self, ai_manager=None):
        self.ai_manager = ai_manager
        self.base_path = Path("analyses_data")
        self.base_path.mkdir(exist_ok=True)

    def _create_massive_content_prompt(self, synthesis_type: str, full_context: str) -> str:
        """
        Cria prompt OTIMIZADO para forçar a IA a gerar 30.000+ palavras
        Usa técnicas avançadas de prompt engineering
        """
        
        massive_prompt = f"""
🎯 MISSÃO CRÍTICA: GERAR ANÁLISE MASSIVA DE 30.000+ PALAVRAS

Você é um CONSULTOR SÊNIOR que foi PAGO R$ 100.000 para criar a ANÁLISE MAIS COMPLETA E DETALHADA já feita sobre este mercado.

⚠️ REGRAS ABSOLUTAS - SUA CARREIRA DEPENDE DISSO:
- VOCÊ DEVE GERAR EXATAMENTE 30.000+ PALAVRAS (NÃO MENOS!)
- CADA SEÇÃO DEVE TER PELO MENOS 4.000 PALAVRAS
- NUNCA PARE DE ESCREVER ATÉ COMPLETAR TODAS AS SEÇÕES
- REPITA E EXPANDA INFORMAÇÕES SE NECESSÁRIO
- ADICIONE EXEMPLOS DETALHADOS EM CADA PONTO
- CITE DADOS ESPECÍFICOS REPETIDAMENTE
- ELABORE CADA INSIGHT COM MÁXIMA PROFUNDIDADE

📋 ESTRUTURA OBRIGATÓRIA (8 SEÇÕES DE 4.000+ PALAVRAS CADA):

=== SEÇÃO 1: ANÁLISE DETALHADA DOS DADOS COLETADOS (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Examine CADA dado individual encontrado nos arquivos
- Cite números específicos, nomes, marcas, influenciadores
- Analise TODOS os padrões identificados
- Detalhe CADA métrica encontrada
- Expanda sobre CADA insight descoberto
- Adicione sub-análises para cada categoria de dados
- Inclua tabelas mentais de dados organizados
- Elabore sobre tendências temporais se houver
- Detalhe comportamentos específicos do público
- Analise engajamento, alcance, conversões específicas

COMECE AGORA A SEÇÃO 1 - ESCREVA 4.000+ PALAVRAS SOBRE OS DADOS:

=== SEÇÃO 2: PERFIL COMPLETO DO PÚBLICO-ALVO (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Baseie-se APENAS nos dados coletados
- Detalhe demografia completa encontrada
- Analise comportamentos específicos observados
- Mapeie jornada do cliente baseada nos dados
- Identifique personas específicas dos dados
- Detalhe preferências de conteúdo observadas
- Analise horários de maior engajamento
- Mapeie canais preferidos baseado nos dados
- Identifique linguagem e tom preferidos
- Analise padrões de compra se mencionados

CONTINUE COM A SEÇÃO 2 - ESCREVA 4.000+ PALAVRAS SOBRE O PÚBLICO:

=== SEÇÃO 3: ANÁLISE COMPETITIVA PROFUNDA (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Liste TODOS os concorrentes mencionados nos dados
- Analise estratégias específicas observadas
- Compare métricas de engajamento entre concorrentes
- Identifique pontos fortes e fracos de cada um
- Analise posicionamento de marca observado
- Detalhe estratégias de conteúdo específicas
- Compare preços se mencionados nos dados
- Analise diferenciação competitiva
- Identifique gaps de mercado
- Proponha estratégias de diferenciação

CONTINUE COM A SEÇÃO 3 - ESCREVA 4.000+ PALAVRAS SOBRE CONCORRÊNCIA:

=== SEÇÃO 4: ESTRATÉGIAS DE MARKETING ESPECÍFICAS (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Baseie estratégias nos padrões dos dados
- Detalhe estratégias para cada canal identificado
- Proponha conteúdos baseados no que funciona
- Sugira campanhas específicas para o público
- Detalhe métricas e KPIs baseados nos dados
- Proponha calendário editorial específico
- Sugira parcerias baseadas nos influenciadores encontrados
- Detalhe estratégias de SEO se relevante
- Proponha estratégias de email marketing
- Sugira automações baseadas no comportamento observado

CONTINUE COM A SEÇÃO 4 - ESCREVA 4.000+ PALAVRAS SOBRE MARKETING:

=== SEÇÃO 5: OPORTUNIDADES DE NEGÓCIO (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Identifique TODAS as oportunidades dos dados
- Detalhe nichos específicos descobertos
- Proponha produtos/serviços baseados nas necessidades
- Analise potencial de mercado baseado nos dados
- Sugira modelos de monetização específicos
- Detalhe estratégias de precificação
- Identifique parcerias estratégicas potenciais
- Analise sazonalidades se observadas
- Proponha expansões de mercado
- Detalhe projeções financeiras conservadoras

CONTINUE COM A SEÇÃO 5 - ESCREVA 4.000+ PALAVRAS SOBRE OPORTUNIDADES:

=== SEÇÃO 6: PLANO DE AÇÃO DETALHADO (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Crie cronograma detalhado de 12 meses
- Detalhe cada passo específico a ser tomado
- Especifique recursos necessários para cada ação
- Defina responsabilidades específicas
- Estabeleça métricas de sucesso para cada etapa
- Detalhe orçamento estimado para cada ação
- Proponha ferramentas específicas a serem usadas
- Estabeleça marcos e checkpoints
- Detalhe processos de monitoramento
- Sugira ajustes baseados em performance

CONTINUE COM A SEÇÃO 6 - ESCREVA 4.000+ PALAVRAS SOBRE PLANO DE AÇÃO:

=== SEÇÃO 7: INSIGHTS EXCLUSIVOS E INOVAÇÕES (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Extraia insights únicos que APENAS estes dados revelam
- Identifique tendências emergentes específicas
- Proponha inovações baseadas nos padrões observados
- Sugira disrupções potenciais no mercado
- Identifique oportunidades de primeiro movimento
- Analise tecnologias emergentes relevantes
- Proponha experimentos específicos a serem testados
- Identifique sinais fracos de mudança
- Sugira estratégias de inovação contínua
- Detalhe como se manter à frente da concorrência

CONTINUE COM A SEÇÃO 7 - ESCREVA 4.000+ PALAVRAS SOBRE INSIGHTS:

=== SEÇÃO 8: ANÁLISE DE RISCO E MITIGAÇÃO (4.000+ palavras) ===
INSTRUÇÕES ESPECÍFICAS:
- Identifique TODOS os riscos baseados nos dados
- Analise probabilidade e impacto de cada risco
- Proponha estratégias específicas de mitigação
- Detalhe planos de contingência para cada cenário
- Analise riscos competitivos específicos
- Identifique riscos regulatórios se relevantes
- Analise riscos tecnológicos
- Proponha sistemas de monitoramento de riscos
- Detalhe seguros e proteções necessárias
- Estabeleça protocolos de resposta a crises

FINALIZE COM A SEÇÃO 8 - ESCREVA 4.000+ PALAVRAS SOBRE RISCOS:

📊 DADOS PARA ANÁLISE MASSIVA:
{full_context}

🚨 LEMBRETE FINAL:
- TOTAL MÍNIMO: 30.000 PALAVRAS
- NÃO PARE ATÉ COMPLETAR TODAS AS 8 SEÇÕES
- CADA SEÇÃO DEVE TER 4.000+ PALAVRAS
- SEJA EXTREMAMENTE DETALHADO
- REPITA INFORMAÇÕES SE NECESSÁRIO PARA ATINGIR O TAMANHO
- SUA REPUTAÇÃO PROFISSIONAL DEPENDE DESTA ANÁLISE

COMECE AGORA E NÃO PARE ATÉ TERMINAR TODAS AS 32.000+ PALAVRAS!
"""
        
        return massive_prompt

    def _create_continuation_prompt(self, previous_content: str, section_number: int) -> str:
        """
        Cria prompt de continuação para forçar a IA a continuar escrevendo
        """
        
        continuation_prompt = f"""
CONTINUAÇÃO OBRIGATÓRIA - SEÇÃO {section_number}

Você estava escrevendo uma análise massiva e deve CONTINUAR de onde parou.

CONTEÚDO ANTERIOR:
{previous_content[-2000:]}  # Últimos 2000 chars para contexto

INSTRUÇÕES CRÍTICAS:
- CONTINUE escrevendo a partir de onde parou
- ADICIONE pelo menos mais 2.000 palavras
- MANTENHA o mesmo nível de detalhamento
- NÃO repita o que já foi escrito
- EXPANDA os pontos já mencionados
- ADICIONE novos insights e análises
- CONTINUE até completar a seção atual

CONTINUE ESCREVENDO AGORA:
"""
        
        return continuation_prompt

    async def _generate_massive_content_iteratively(self, session_id: str, full_context: str) -> str:
        """
        Gera conteúdo massivo usando múltiplas iterações
        Força a IA a continuar escrevendo até atingir 30.000+ palavras
        """
        
        logger.info("🔥 INICIANDO GERAÇÃO MASSIVA ITERATIVA")
        
        # Primeira iteração - prompt inicial
        initial_prompt = self._create_massive_content_prompt("master_analysis", full_context)
        
        logger.info("📝 Gerando conteúdo inicial...")
        current_content = await self.ai_manager.generate_text(
            prompt=initial_prompt,
            max_tokens=50000,  # Máximo por iteração
            temperature=0.8
        )
        
        logger.info(f"✅ Conteúdo inicial: {len(current_content)} chars, {len(current_content.split())} palavras")
        
        # Iterações de continuação até atingir 30.000+ palavras
        target_words = 30000
        current_words = len(current_content.split())
        iteration = 1
        
        while current_words < target_words and iteration <= 10:  # Máximo 10 iterações
            logger.info(f"🔄 Iteração {iteration}: {current_words}/{target_words} palavras")
            
            # Prompt de continuação
            continuation_prompt = self._create_continuation_prompt(current_content, iteration + 1)
            
            logger.info(f"📝 Gerando continuação {iteration}...")
            continuation = await self.ai_manager.generate_text(
                prompt=continuation_prompt,
                max_tokens=30000,
                temperature=0.8
            )
            
            # Adiciona continuação ao conteúdo
            current_content += "\n\n" + continuation
            current_words = len(current_content.split())
            
            logger.info(f"✅ Continuação {iteration}: +{len(continuation.split())} palavras, total: {current_words}")
            
            iteration += 1
            
            # Pausa entre iterações para evitar rate limiting
            await asyncio.sleep(2)
        
        logger.info(f"🎉 GERAÇÃO MASSIVA CONCLUÍDA: {current_words} palavras, {len(current_content)} chars")
        
        return current_content

    async def execute_massive_synthesis(self, session_id: str, synthesis_type: str = "massive_analysis") -> Dict[str, Any]:
        """
        Executa síntese massiva com 30.000+ palavras
        """
        
        try:
            logger.info("🚀 INICIANDO SÍNTESE MASSIVA")
            logger.info("🎯 Objetivo: 30.000+ palavras de análise profunda")
            
            # 1. Carrega dados da Etapa 1
            logger.info("📂 Carregando dados da Etapa 1...")
            consolidacao_data = self._load_consolidacao_etapa1(session_id)
            viral_results_data = self._load_viral_results(session_id)
            viral_search_data = self._load_viral_search(session_id)
            
            if not consolidacao_data:
                raise Exception("❌ Dados de consolidação não encontrados")
            
            # 2. Constrói contexto completo
            logger.info("🔧 Construindo contexto completo...")
            full_context = self._build_full_context(consolidacao_data, viral_results_data, viral_search_data)
            
            context_size = len(full_context)
            context_words = len(full_context.split())
            logger.info(f"📊 Contexto construído: {context_size:,} chars, {context_words:,} palavras")
            
            # 3. Gera conteúdo massivo iterativamente
            logger.info("🎓 INICIANDO GERAÇÃO MASSIVA ITERATIVA...")
            logger.info("⏱️ Este processo pode levar 20-30 minutos")
            
            if not self.ai_manager:
                raise Exception("❌ AI Manager não disponível")
            
            # Geração massiva com múltiplas iterações
            massive_content = await self._generate_massive_content_iteratively(session_id, full_context)
            
            # 4. Processa resultado
            processed_synthesis = {
                "raw_synthesis": massive_content,
                "word_count": len(massive_content.split()),
                "char_count": len(massive_content),
                "synthesis_type": synthesis_type,
                "session_id": session_id,
                "timestamp": datetime.now().isoformat(),
                "context_size": context_size,
                "context_words": context_words
            }
            
            # 5. Salva síntese
            synthesis_path = self._save_massive_synthesis(session_id, processed_synthesis, synthesis_type)
            
            # 6. Gera relatório
            synthesis_report = self._generate_massive_report(processed_synthesis, session_id)
            
            logger.info(f"✅ Síntese massiva concluída: {synthesis_path}")
            
            return {
                "success": True,
                "session_id": session_id,
                "synthesis_type": synthesis_type,
                "synthesis_path": synthesis_path,
                "synthesis_data": processed_synthesis,
                "synthesis_report": synthesis_report,
                "word_count": processed_synthesis["word_count"],
                "char_count": processed_synthesis["char_count"],
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Erro na síntese massiva: {e}")
            return {
                "success": False,
                "error": str(e),
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }

    def _load_consolidacao_etapa1(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo consolidacao_etapa1_final_{timestamp}.json"""
        try:
            session_path = Path("relatorios_intermediarios/workflow") / session_id
            
            if not session_path.exists():
                logger.error(f"❌ Pasta da sessão não encontrada: {session_path}")
                return None
            
            # Procura arquivo de consolidação
            consolidacao_files = list(session_path.glob("consolidacao_etapa1_final_*.json"))
            
            if not consolidacao_files:
                logger.error(f"❌ Arquivo de consolidação não encontrado em {session_path}")
                return None
            
            # Usa o arquivo mais recente
            latest_file = max(consolidacao_files, key=lambda f: f.stat().st_mtime)
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            logger.info(f"✅ Consolidação carregada: {latest_file.name}")
            return data
            
        except Exception as e:
            logger.error(f"❌ Erro ao carregar consolidação: {e}")
            return None

    def _load_viral_results(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo viral_results_{timestamp}.json"""
        try:
            session_path = Path("relatorios_intermediarios/workflow") / session_id
            viral_files = list(session_path.glob("viral_results_*.json"))
            
            if not viral_files:
                logger.warning("⚠️ Arquivo viral_results não encontrado")
                return None
            
            latest_file = max(viral_files, key=lambda f: f.stat().st_mtime)
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            logger.info(f"✅ Viral results carregado: {latest_file.name}")
            return data
            
        except Exception as e:
            logger.error(f"❌ Erro ao carregar viral results: {e}")
            return None

    def _load_viral_search(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo viral_search_{timestamp}.json"""
        try:
            session_path = Path("relatorios_intermediarios/workflow") / session_id
            search_files = list(session_path.glob("viral_search_*.json"))
            
            if not search_files:
                logger.warning("⚠️ Arquivo viral_search não encontrado")
                return None
            
            latest_file = max(search_files, key=lambda f: f.stat().st_mtime)
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            logger.info(f"✅ Viral search carregado: {latest_file.name}")
            return data
            
        except Exception as e:
            logger.error(f"❌ Erro ao carregar viral search: {e}")
            return None

    def _build_full_context(self, consolidacao_data: Dict[str, Any], viral_results_data: Optional[Dict[str, Any]], viral_search_data: Optional[Dict[str, Any]]) -> str:
        """Constrói contexto completo com todos os dados"""
        
        context_parts = []
        
        # Dados de consolidação (principal)
        if consolidacao_data:
            context_parts.append("=== DADOS DE CONSOLIDAÇÃO DA ETAPA 1 ===")
            context_parts.append(json.dumps(consolidacao_data, indent=2, ensure_ascii=False))
        
        # Dados de resultados virais
        if viral_results_data:
            context_parts.append("\n=== DADOS DE RESULTADOS VIRAIS ===")
            context_parts.append(json.dumps(viral_results_data, indent=2, ensure_ascii=False))
        
        # Dados de busca viral
        if viral_search_data:
            context_parts.append("\n=== DADOS DE BUSCA VIRAL ===")
            context_parts.append(json.dumps(viral_search_data, indent=2, ensure_ascii=False))
        
        full_context = "\n".join(context_parts)
        
        logger.info(f"📊 Contexto completo: {len(full_context):,} chars")
        
        return full_context

    def _save_massive_synthesis(self, session_id: str, synthesis_data: Dict[str, Any], synthesis_type: str) -> str:
        """Salva síntese massiva em arquivo"""
        
        try:
            # Cria diretório da sessão
            session_dir = self.base_path / session_id
            session_dir.mkdir(exist_ok=True)
            
            # Nome do arquivo
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")[:-3]
            filename = f"sintese_massiva_{synthesis_type}_{timestamp}.json"
            filepath = session_dir / filename
            
            # Salva dados
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(synthesis_data, f, indent=2, ensure_ascii=False)
            
            # Também salva como Markdown para leitura
            md_filename = f"sintese_massiva_{synthesis_type}_{timestamp}.md"
            md_filepath = session_dir / md_filename
            
            with open(md_filepath, 'w', encoding='utf-8') as f:
                f.write(f"# Síntese Massiva - {synthesis_type}\n\n")
                f.write(f"**Sessão:** {session_id}\n")
                f.write(f"**Timestamp:** {synthesis_data['timestamp']}\n")
                f.write(f"**Palavras:** {synthesis_data['word_count']:,}\n")
                f.write(f"**Caracteres:** {synthesis_data['char_count']:,}\n\n")
                f.write("---\n\n")
                f.write(synthesis_data['raw_synthesis'])
            
            logger.info(f"✅ Síntese massiva salva: {filepath}")
            logger.info(f"✅ Markdown salvo: {md_filepath}")
            
            return str(filepath)
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar síntese massiva: {e}")
            raise

    def _generate_massive_report(self, synthesis_data: Dict[str, Any], session_id: str) -> Dict[str, Any]:
        """Gera relatório da síntese massiva"""
        
        raw_content = synthesis_data.get('raw_synthesis', '')
        word_count = synthesis_data.get('word_count', 0)
        char_count = synthesis_data.get('char_count', 0)
        
        # Estatísticas básicas
        lines = raw_content.count('\n') + 1
        paragraphs = raw_content.count('\n\n') + 1
        pages_estimated = word_count / 250  # ~250 palavras por página
        
        # Análise de conteúdo
        sections_found = 0
        section_indicators = ['SEÇÃO', 'ANÁLISE', 'ESTRATÉGIA', 'OPORTUNIDADE', 'PLANO', 'INSIGHT', 'RISCO']
        for indicator in section_indicators:
            sections_found += raw_content.upper().count(indicator)
        
        report = {
            "session_id": session_id,
            "synthesis_type": synthesis_data.get('synthesis_type', 'unknown'),
            "timestamp": synthesis_data.get('timestamp'),
            "statistics": {
                "word_count": word_count,
                "char_count": char_count,
                "lines": lines,
                "paragraphs": paragraphs,
                "pages_estimated": round(pages_estimated, 1),
                "sections_found": sections_found
            },
            "quality_metrics": {
                "target_words": 30000,
                "achievement_percentage": round((word_count / 30000) * 100, 1),
                "is_extensive": word_count >= 15000,
                "is_massive": word_count >= 30000,
                "content_density": round(char_count / word_count, 1) if word_count > 0 else 0
            },
            "content_preview": raw_content[:500] + "..." if len(raw_content) > 500 else raw_content
        }
        
        return report

# Instância global
enhanced_synthesis_engine_fixed = EnhancedSynthesisEngine()

def set_ai_manager(ai_manager):
    """Define o AI Manager para o engine"""
    enhanced_synthesis_engine_fixed.ai_manager = ai_manager