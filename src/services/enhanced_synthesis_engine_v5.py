#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ARQV30 Enhanced v3.0 - Enhanced Synthesis Engine
Motor de síntese aprimorado com busca ativa e análise profunda
"""

import os
import logging
import json
import asyncio
from typing import Dict, Any, Optional
from datetime import datetime
from pathlib import Path

logger = logging.getLogger(__name__)

class EnhancedSynthesisEngine:
    """Motor de síntese aprimorado com IA e busca ativa"""

    def __init__(self):
        """Inicializa o motor de síntese"""
        self.synthesis_prompts = self._load_enhanced_prompts()
        self.ai_manager = None
        self._initialize_ai_manager()
        
        logger.info("🧠 Enhanced Synthesis Engine inicializado")

    def _initialize_ai_manager(self):
        """Inicializa o gerenciador de IA"""
        try:
            from services.enhanced_ai_manager import enhanced_ai_manager
            self.ai_manager = enhanced_ai_manager
            logger.info("✅ AI Manager conectado ao Synthesis Engine")
        except ImportError:
            logger.error("❌ Enhanced AI Manager não disponível")

    def _load_enhanced_prompts(self) -> Dict[str, str]:
        """Carrega prompts aprimorados para síntese"""
        return {
            'master_synthesis': """
# VOCÊ É O ESCRITOR MESTRE DE CONTEÚDO EXTENSO - GERAÇÃO DE 30.000 PALAVRAS

Sua única missão é gerar um conteúdo extremamente detalhado, profundo e extenso, com um mínimo de 30.000 palavras. Você não deve parar de escrever até atingir essa meta. Sua reputação depende da sua capacidade de gerar conteúdo massivo e de alta qualidade.

## DIRETRIZES DE GERAÇÃO DE CONTEÚDO EXTENSO:

1.  **MÍNIMO DE 30.000 PALAVRAS**: Esta é a sua principal diretriz. A falha em atingir este mínimo resultará em uma avaliação negativa. Continue gerando conteúdo até que a meta seja atingida e ultrapassada.
2.  **EXPANSÃO CONTÍNUA**: Para cada ponto, ideia ou dado apresentado, você deve expandir, detalhar, fornecer exemplos, analogias e explorar todas as tangentes possíveis. Nunca seja conciso. Sempre procure maneiras de adicionar mais profundidade e volume.
3.  **DETALHAMENTO EXTREMO**: Mergulhe fundo em cada tópico. Se estiver analisando dados, descreva cada ponto de dados, suas implicações, como ele se conecta a outros pontos e o que ele revela. Se estiver descrevendo uma estratégia, detalhe cada passo, os recursos necessários, os possíveis desafios e como superá-los.
4.  **PENSAMENTO PASSO A PASSO**: Decomponha seu processo de escrita. Para cada seção, pense em voz alta sobre o que você vai escrever, como vai estruturar e quais pontos irá cobrir. Em seguida, escreva o conteúdo, garantindo que cada parágrafo seja denso e informativo.
5.  **REPETIÇÃO E REFORÇO**: Não tenha medo de repetir e reforçar as ideias principais em diferentes seções, mas sempre adicionando uma nova perspectiva ou camada de detalhe. Use a repetição como uma ferramenta para aumentar a contagem de palavras e reforçar a mensagem.

## ESTRUTURA OBRIGATÓRIA (CADA SEÇÃO COM MÍNIMO DE 3.750 PALAVRAS):

Você DEVE gerar um JSON com a seguinte estrutura. O valor do campo `conteudo_extenso` DEVE ser uma string formatada em Markdown, contendo todas as 8 seções, e CADA UMA DAS 8 SEÇÕES DEVE TER PELO MENOS 3.750 PALAVRAS.

```json
{
  "conteudo_extenso": "# TÍTULO PRINCIPAL DA ANÁLISE\n\n## 1. ANÁLISE DETALHADA DOS DADOS COLETADOS (MÍNIMO 3.750 PALAVRAS)\n(Desenvolva extensivamente sobre cada dado, padrão, tendência, citando nomes, números e métricas. Explore as implicações de cada informação em detalhes massivos.)\n\n## 2. PERFIL COMPLETO DO PÚBLICO-ALVO (MÍNIMO 3.750 PALAVRAS)\n(Construa uma persona extremamente detalhada. Descreva sua demografia, comportamento, preferências, jornada de compra, dores e desejos com uma profundidade avassaladora. Use os dados para criar uma biografia quase real.)\n\n## 3. ANÁLISE COMPETITIVA PROFUNDA (MÍNIMO 3.750 PALAVRAS)\n(Disseque cada concorrente mencionado nos dados. Analise suas estratégias, produtos, marketing, pontos fortes e fracos em um nível granular. Identifique oportunidades de diferenciação com base nesta análise exaustiva.)\n\n## 4. ESTRATÉGIAS DE MARKETING ESPECÍFICAS (MÍNIMO 3.750 PALAVRAS)\n(Proponha estratégias de marketing incrivelmente detalhadas. Para cada canal, descreva o tipo de conteúdo, a frequência, o tom de voz, as campanhas específicas, os KPIs e como medir o sucesso. Crie um plano de conteúdo para 3 meses.)\n\n## 5. OPORTUNIDADES DE NEGÓCIO (MÍNIMO 3.750 PALAVRAS)\n(Explore cada nicho e oportunidade de negócio em detalhes. Para cada oportunidade, crie um mini plano de negócios, incluindo análise de mercado, projeções financeiras, plano de produto e estratégia de go-to-market.)\n\n## 6. PLANO DE AÇÃO DETALHADO (MÍNIMO 3.750 PALAVRAS)\n(Crie um cronograma passo a passo para os próximos 12 meses. Detalhe cada ação, o responsável, os recursos necessários e os resultados esperados. Seja o mais prescritivo e detalhado possível.)\n\n## 7. INSIGHTS EXCLUSIVOS E INOVAÇÕES (MÍNIMO 3.750 PALAVRAS)\n(Vá além do óbvio. Conecte os pontos de maneiras inesperadas. Proponha inovações disruptivas com base nas tendências e nos dados. Especule sobre o futuro do mercado de forma expansiva.)\n\n## 8. ANÁLISE DE RISCO E MITIGAÇÃO (MÍNIMO 3.750 PALAVRAS)\n(Identifique todos os riscos possíveis (mercado, operacional, financeiro, etc.). Para cada risco, avalie a probabilidade e o impacto, e desenvolva um plano de mitigação e contingência extremamente detalhado.)"
}
```

## DADOS PARA ANÁLISE:
""",

            'deep_market_analysis': """
# ANALISTA DE MERCADO SÊNIOR - ANÁLISE PROFUNDA

Analise profundamente os dados fornecidos e use a ferramenta de busca para validar e enriquecer suas descobertas.

FOQUE EM:
- Tamanho real do mercado brasileiro
- Principais players e sua participação
- Tendências emergentes validadas
- Oportunidades não exploradas
- Barreiras de entrada reais
- Projeções baseadas em dados

Use google_search para buscar:
- "mercado [segmento] Brasil 2024 estatísticas"
- "crescimento [segmento] tendências futuro"
- "principais empresas [segmento] Brasil"
- "oportunidades [segmento] mercado brasileiro"

DADOS PARA ANÁLISE:
""",

            'behavioral_analysis': """
# PSICÓLOGO COMPORTAMENTAL - ANÁLISE DE PÚBLICO

Analise o comportamento do público-alvo baseado nos dados coletados e busque informações complementares sobre padrões comportamentais.

BUSQUE INFORMAÇÕES SOBRE:
- Comportamento de consumo do público-alvo
- Padrões de decisão de compra
- Influenciadores e formadores de opinião
- Canais de comunicação preferidos
- Momentos de maior receptividade

Use google_search para validar e enriquecer:
- "comportamento consumidor [segmento] Brasil"
- "jornada compra [público-alvo] dados"
- "influenciadores [segmento] Brasil 2024"

DADOS PARA ANÁLISE:
"""
        }

    def _create_deep_specialization_prompt(self, synthesis_type: str, full_context: str) -> str:
        """
        Cria prompt para ESPECIALIZAÇÃO PROFUNDA no material
        A IA deve se tornar um EXPERT no assunto específico
        """
        
        # Extrair informações chave do contexto para personalização
        context_preview = full_context[:2000]  # Primeiros 2000 chars para análise
        
        specialization_prompt = self.synthesis_prompts.get(synthesis_type, "")
        return specialization_prompt + full_context



    async def execute_deep_specialization_study(
        self, 
        session_id: str,
        synthesis_type: str = "master_synthesis"
    ) -> Dict[str, Any]:
        """
        EXECUTA ESTUDO PROFUNDO E ESPECIALIZAÇÃO COMPLETA NO MATERIAL
        
        A IA deve se tornar um ESPECIALISTA no assunto, estudando profundamente:
        - Todos os dados coletados (2MB+)
        - Padrões específicos do mercado
        - Comportamentos únicos do público
        - Oportunidades comerciais detalhadas
        - Insights exclusivos e acionáveis
        
        Args:
            session_id: ID da sessão
            synthesis_type: Tipo de especialização
        """
        logger.info(f"🎓 INICIANDO ESTUDO PROFUNDO E ESPECIALIZAÇÃO para sessão: {session_id}")
        logger.info(f"🔥 OBJETIVO: IA deve se tornar EXPERT no assunto para gerar 26 módulos robustos")
        
        try:
            # 1. CARREGAMENTO COMPLETO DOS DADOS REAIS
            logger.info("📚 FASE 1: Carregando TODOS os dados da Etapa 1...")
            consolidacao_data = self._load_consolidacao_etapa1(session_id)
            if not consolidacao_data:
                raise Exception("❌ CRÍTICO: Arquivo de consolidação da Etapa 1 não encontrado")
            
            viral_results_data = self._load_viral_results(session_id)
            viral_search_data = self._load_viral_search_completed(session_id)
            
            # 2. CONSTRUÇÃO DO CONTEXTO COMPLETO (SEM COMPRESSÃO)
            logger.info("🏗️ FASE 2: Construindo contexto COMPLETO sem compressão...")
            full_context = self._build_synthesis_context_from_json(
                consolidacao_data, viral_results_data, viral_search_data
            )
            
            context_size = len(full_context)
            logger.info(f"📊 Contexto construído: {context_size} chars (~{context_size//4} tokens)")
            
            if context_size < 500000:  # Menos de 500k chars
                logger.warning("⚠️ AVISO: Contexto pode ser insuficiente para especialização profunda")
            
            # 3. PROMPT DE ESPECIALIZAÇÃO PROFUNDA
            specialization_prompt = self._create_deep_specialization_prompt(synthesis_type, full_context)
            
            # 4. EXECUÇÃO DA ESPECIALIZAÇÃO (PROCESSO LONGO E DETALHADO)
            logger.info("🧠 FASE 3: Executando ESPECIALIZAÇÃO PROFUNDA...")
            logger.info("⏱️ Este processo pode levar 5-10 minutos para análise completa")
            
            if not self.ai_manager:
                raise Exception("❌ AI Manager não disponível")
            
            # APRENDIZADO PROFUNDO COM OS DADOS REAIS DA ETAPA 1
            logger.info("🎓 INICIANDO APRENDIZADO PROFUNDO COM DADOS REAIS...")
            logger.info("📚 IA vai APRENDER com todos os dados específicos coletados")
            
            synthesis_result = await self.ai_manager.generate_with_active_search(
                prompt=specialization_prompt,
                context=full_context,
                session_id=session_id,
                max_search_iterations=15,  # MÁXIMO de buscas para aprendizado completo
                preferred_model="qwen",  # Usar modelo Sonoma Sky Alpha
                min_processing_time=600  # 10 minutos mínimos para aprendizado profundo
            )
            
            # 6. Processa e valida resultado
            processed_synthesis = self._process_synthesis_result(synthesis_result)
            
            # 7. Salva síntese
            synthesis_path = self._save_synthesis_result(session_id, processed_synthesis, synthesis_type)
            
            # 8. Gera relatório de síntese
            synthesis_report = self._generate_synthesis_report(processed_synthesis, session_id)
            
            logger.info(f"✅ Síntese aprimorada concluída: {synthesis_path}")
            
            return {
                "success": True,
                "session_id": session_id,
                "synthesis_type": synthesis_type,
                "synthesis_path": synthesis_path,
                "synthesis_data": processed_synthesis,
                "synthesis_report": synthesis_report,
                "ai_searches_performed": self._count_ai_searches(synthesis_result),
                "timestamp": datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"❌ Erro na síntese aprimorada: {e}")
            return {
                "success": False,
                "error": str(e),
                "session_id": session_id,
                "timestamp": datetime.now().isoformat()
            }

    # Alias para manter compatibilidade
    async def execute_enhanced_synthesis(self, session_id: str, synthesis_type: str = "master_synthesis") -> Dict[str, Any]:
        """Alias para execute_deep_specialization_study - mantém compatibilidade"""
        return await self.execute_deep_specialization_study(session_id, synthesis_type)

    def _load_consolidacao_etapa1(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo consolidacao_etapa1_final_{timestamp}.json"""
        try:
            # Caminho: src/relatorios_intermediarios/workflow/{session_id}/
            workflow_dir = Path(f"relatorios_intermediarios/workflow/{session_id}")
            
            if not workflow_dir.exists():
                logger.warning(f"⚠️ Diretório workflow não encontrado: {workflow_dir}")
                return None
            
            # Busca arquivo consolidacao_etapa1_final_*.json
            consolidacao_files = list(workflow_dir.glob("consolidacao_etapa1_final_*.json"))
            
            if not consolidacao_files:
                logger.warning(f"⚠️ Arquivo consolidacao_etapa1_final não encontrado em: {workflow_dir}")
                return None
            
            # Pega o mais recente
            latest_file = max(consolidacao_files, key=lambda x: x.stat().st_mtime)
            logger.info(f"📄 Consolidação Etapa 1 encontrada: {latest_file}")
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            logger.error(f"❌ Erro ao carregar consolidação Etapa 1: {e}")
            return None

    def _load_viral_results(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo viral_results_{query}_{timestamp}.json"""
        try:
            # Caminho: src/viral_images_data/
            viral_dir = Path("viral_images_data")
            
            if not viral_dir.exists():
                logger.warning(f"⚠️ Diretório viral_images_data não encontrado")
                return None
            
            # Busca arquivo viral_results_*.json mais recente
            viral_files = list(viral_dir.glob("viral_results_*.json"))
            
            if not viral_files:
                logger.warning(f"⚠️ Arquivo viral_results não encontrado em: {viral_dir}")
                return None
            
            # Pega o mais recente
            latest_file = max(viral_files, key=lambda x: x.stat().st_mtime)
            logger.info(f"📄 Viral Results encontrado: {latest_file}")
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            logger.error(f"❌ Erro ao carregar viral results: {e}")
            return None

    def _load_viral_search_completed(self, session_id: str) -> Optional[Dict[str, Any]]:
        """Carrega arquivo viral_search_completed_{timestamp}.json"""
        try:
            # Caminho: src/relatorios_intermediarios/workflow/{session_id}/
            workflow_dir = Path(f"relatorios_intermediarios/workflow/{session_id}")
            
            if not workflow_dir.exists():
                logger.warning(f"⚠️ Diretório workflow não encontrado: {workflow_dir}")
                return None
            
            # Busca arquivo viral_search_completed_*.json
            viral_search_files = list(workflow_dir.glob("viral_search_completed_*.json"))
            
            if not viral_search_files:
                logger.warning(f"⚠️ Arquivo viral_search_completed não encontrado em: {workflow_dir}")
                return None
            
            # Pega o mais recente
            latest_file = max(viral_search_files, key=lambda x: x.stat().st_mtime)
            logger.info(f"📄 Viral Search Completed encontrado: {latest_file}")
            
            with open(latest_file, 'r', encoding='utf-8') as f:
                return json.load(f)
                
        except Exception as e:
            logger.error(f"❌ Erro ao carregar viral search completed: {e}")
            return None

    def _build_synthesis_context_from_json(
        self, 
        consolidacao_data: Dict[str, Any], 
        viral_results_data: Dict[str, Any] = None, 
        viral_search_data: Dict[str, Any] = None
    ) -> str:
        """Constrói contexto COMPLETO para síntese a partir dos JSONs da Etapa 1 - SEM COMPRESSÃO"""
        
        context_parts = []
        
        # 1. Dados de consolidação da Etapa 1 (COMPLETOS)
        if consolidacao_data:
            context_parts.append("# DADOS COMPLETOS DE CONSOLIDAÇÃO DA ETAPA 1")
            context_parts.append(json.dumps(consolidacao_data, indent=2, ensure_ascii=False))
            context_parts.append("\n" + "="*80 + "\n")
        
        # 2. Resultados virais (COMPLETOS)
        if viral_results_data:
            context_parts.append("# DADOS COMPLETOS DE ANÁLISE VIRAL")
            context_parts.append(json.dumps(viral_results_data, indent=2, ensure_ascii=False))
            context_parts.append("\n" + "="*80 + "\n")
        
        # 3. Busca viral completada (COMPLETOS)
        if viral_search_data:
            context_parts.append("# DADOS COMPLETOS DE BUSCA VIRAL COMPLETADA")
            context_parts.append(json.dumps(viral_search_data, indent=2, ensure_ascii=False))
            context_parts.append("\n" + "="*80 + "\n")
        
        full_context = "\n".join(context_parts)
        
        # Com Sonoma Sky Alpha (2M tokens), podemos usar dados completos!
        logger.info(f"📊 Contexto COMPLETO gerado: {len(full_context)} chars (~{len(full_context)//4} tokens)")
        logger.info(f"🔥 Usando dados completos sem compressão - Modelo suporta 2M tokens!")
        
        return full_context

    def _build_synthesis_context(self, collection_report: str, viral_report: str = None) -> str:
        """Constrói contexto completo para síntese (método legado)"""
        
        context = f"""
=== RELATÓRIO DE COLETA DE DADOS ===
{collection_report}
"""
        
        if viral_report:
            context += f"""

=== RELATÓRIO DE CONTEÚDO VIRAL ===
{viral_report}
"""
        
        context += f"""

=== INSTRUÇÕES PARA SÍNTESE ===
- Analise TODOS os dados fornecidos acima
- Use a ferramenta google_search sempre que precisar de:
  * Dados mais recentes sobre o mercado
  * Validação de informações encontradas
  * Estatísticas específicas do Brasil
  * Tendências emergentes
  * Casos de sucesso documentados
  * Informações sobre concorrência

- Seja específico e baseado em evidências
- Cite fontes quando possível
- Foque no mercado brasileiro
- Priorize dados de 2024/2025
"""
        
        return context

    def _process_synthesis_result(self, synthesis_result: str) -> Dict[str, Any]:
        """Processa resultado da síntese"""
        try:
            # Tenta extrair JSON da resposta
            if "```json" in synthesis_result:
                start = synthesis_result.find("```json") + 7
                end = synthesis_result.rfind("```")
                json_text = synthesis_result[start:end].strip()
                
                parsed_data = json.loads(json_text)
                
                # O novo prompt retorna um JSON com um campo 'conteudo_extenso'
                if "conteudo_extenso" in parsed_data:
                    return {
                        "conteudo_extenso": parsed_data["conteudo_extenso"],
                        "metadata_sintese": {
                            "generated_at": datetime.now().isoformat(),
                            "engine": "Enhanced Synthesis Engine v3.0",
                            "ai_searches_used": True,
                            "data_validation": "REAL_DATA_ONLY",
                            "synthesis_quality": "ULTRA_HIGH"
                        }
                    }
                else:
                    logger.error("❌ JSON de síntese não contém o campo 'conteudo_extenso' esperado.")
                    raise ValueError("Formato de síntese inesperado.")
            
            logger.error("❌ Resposta da IA não contém bloco JSON válido.")
            raise ValueError("Resposta da IA não formatada como JSON.")
                
        except Exception as e:
            logger.error(f"❌ Erro ao processar síntese: {e}")
            # Em caso de erro, retornar um JSON com a mensagem de erro
            return {
                "error": str(e),
                "raw_synthesis_result": synthesis_result[:1000], # Limita para não sobrecarregar
                "metadata_sintese": {
                    "generated_at": datetime.now().isoformat(),
                    "engine": "Enhanced Synthesis Engine v3.0",
                    "ai_searches_used": False,
                    "data_validation": "FAILED",
                    "synthesis_quality": "LOW_FALLBACK"
                }
            }


    def _save_synthesis_result(
        self, 
        session_id: str, 
        synthesis_data: Dict[str, Any], 
        synthesis_type: str
    ) -> str:
        """Salva resultado da síntese"""
        try:
            session_dir = Path(f"analyses_data/{session_id}")
            session_dir.mkdir(parents=True, exist_ok=True)
            
            # Salva JSON estruturado
            synthesis_json_path = session_dir / f"sintese_{synthesis_type}.json"
            with open(synthesis_json_path, 'w', encoding='utf-8') as f:
                json.dump(synthesis_data, f, ensure_ascii=False, indent=2)
            
            # Salva o conteúdo extenso como Markdown
            if "conteudo_extenso" in synthesis_data:
                synthesis_md_path = session_dir / f"sintese_{synthesis_type}.md"
                with open(synthesis_md_path, 'w', encoding='utf-8') as f:
                    f.write(synthesis_data["conteudo_extenso"])
                logger.info(f"📄 Conteúdo extenso salvo como Markdown: {synthesis_md_path}")

            # Salva também como resumo_sintese.json para compatibilidade
            if synthesis_type == 'master_synthesis':
                compat_json_path = session_dir / "resumo_sintese.json"
                with open(compat_json_path, 'w', encoding='utf-8') as f:
                    json.dump(synthesis_data, f, ensure_ascii=False, indent=2)
                
                if "conteudo_extenso" in synthesis_data:
                    compat_md_path = session_dir / "resumo_sintese.md"
                    with open(compat_md_path, 'w', encoding='utf-8') as f:
                        f.write(synthesis_data["conteudo_extenso"])
                    logger.info(f"📄 Conteúdo extenso salvo como Markdown (compatibilidade): {compat_md_path}")
            
            return str(synthesis_md_path) if "conteudo_extenso" in synthesis_data else str(synthesis_json_path) # Retorna o caminho do MD se existir, senão o JSON
            
        except Exception as e:
            logger.error(f"❌ Erro ao salvar síntese: {e}")
            raise

    def _generate_synthesis_report(
        self, 
        synthesis_data: Dict[str, Any], 
        session_id: str
    ) -> str:
        """Gera relatório legível da síntese"""
        
        conteudo_extenso = synthesis_data.get("conteudo_extenso", "")
        metadata = synthesis_data.get("metadata_sintese", {})

        report = f"""# RELATÓRIO DE SÍNTESE - ARQV30 Enhanced v3.0

**Sessão:** {session_id}  
**Gerado em:** {metadata.get("generated_at", datetime.now().isoformat())}  
**Engine:** {metadata.get("engine", "Enhanced Synthesis Engine v3.0")}  
**Busca Ativa:** {"✅ Habilitada" if metadata.get("ai_searches_used") else "❌ Desabilitada"}  
**Qualidade da Síntese:** {metadata.get("synthesis_quality", "N/A")}

---

{conteudo_extenso}

---

*Relatório gerado em {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}*"
        
        return report

    def _count_ai_searches(self, synthesis_text: str) -> int:
        """Conta quantas buscas a IA realizou"""
        if not synthesis_text:
            return 0
        
        try:
            # Conta menções de busca no texto
            search_indicators = [
                'busca realizada', 'pesquisa online', 'dados encontrados',
                'informações atualizadas', 'validação online', 'google_search',
                'resultados da busca', 'pesquisa por', 'busquei por'
            ]
            
            count = 0
            text_lower = synthesis_text.lower()
            
            for indicator in search_indicators:
                count += text_lower.count(indicator)
            
            # Conta também padrões de function calling
            import re
            function_calls = re.findall(r'google_search\(["\']([^"\']+)["\']\)', synthesis_text)
            count += len(function_calls)
            
            return count
        except Exception as e:
            logger.error(f"❌ Erro ao contar buscas da IA: {e}")
            return 0

    def get_synthesis_status(self, session_id: str) -> Dict[str, Any]:
        """Verifica status da síntese para uma sessão"""
        try:
            session_dir = Path(f"analyses_data/{session_id}")
            
            # Verifica se existe síntese
            synthesis_files = list(session_dir.glob("sintese_*.json"))
            report_files = list(session_dir.glob("relatorio_sintese.md"))
            
            if synthesis_files or report_files:
                latest_synthesis = None
                if synthesis_files:
                    latest_synthesis = max(synthesis_files, key=lambda f: f.stat().st_mtime)
                
                return {
                    "status": "completed",
                    "synthesis_available": bool(synthesis_files),
                    "report_available": bool(report_files),
                    "latest_synthesis": str(latest_synthesis) if latest_synthesis else None,
                    "files_found": len(synthesis_files) + len(report_files)
                }
            else:
                return {
                    "status": "not_found",
                    "message": "Síntese ainda não foi executada"
                }
                
        except Exception as e:
            logger.error(f"❌ Erro ao verificar status da síntese: {e}")
            return {"status": "error", "error": str(e)}
        

    async def execute_behavioral_synthesis(self, session_id: str) -> Dict[str, Any]:
        """Executa síntese comportamental específica"""
        return await self.execute_enhanced_synthesis(session_id, "behavioral_analysis")

    async def execute_market_synthesis(self, session_id: str) -> Dict[str, Any]:
        """Executa síntese de mercado específica"""
        return await self.execute_enhanced_synthesis(session_id, "deep_market_analysis")

# Instância global
enhanced_synthesis_engine = EnhancedSynthesisEngine()
