import os
try:
    import google.generativeai as genai
except Exception:
    genai = None

class LicitacaoAI:
    def __init__(self):
        api_key = os.getenv("GOOGLE_API_KEY")
        if api_key and genai:
            genai.configure(api_key=api_key)
            try:
                self.model = genai.GenerativeModel('gemini-pro')
            except Exception:
                self.model = None
        else:
            self.model = None

    def _ler_processos_antigos(self, modalidade):
        base_path = os.path.join(os.getcwd(), 'backend', 'knowledge_base', modalidade.lower())
        contexto = ""
        if not os.path.exists(base_path):
            return "Nenhum processo modelo encontrado."
        arquivos = [f for f in os.listdir(base_path) if f.endswith('.txt') or f.endswith('.md')][:3]
        for arquivo in arquivos:
            with open(os.path.join(base_path, arquivo), 'r', encoding='utf-8') as f:
                contexto += f"\n--- EXEMPLO DE PROCESSO ANTERIOR ({arquivo}) ---\n"
                contexto += f.read()[:2000]
        return contexto

    def gerar_trecho(self, tipo_documento, secao, dados_processo, instrucao_usuario=None):
        if not self.model:
            return "ERRO: Chave API não configurada ou biblioteca ausente."
        exemplos = self._ler_processos_antigos(dados_processo.get('modalidade', 'dispensa'))
        prompt = f"""Atue como um Procurador Jurídico Especialista em Licitações (Lei 14.133/2021).

TAREFA: Escrever a seção "{secao}" para um documento de "{tipo_documento}".

CONTEXTOS (Processos Antigos):
{exemplos}

DADOS DO NOVO PROCESSO:
Objeto: {dados_processo.get('objeto')}
Itens: {dados_processo.get('itens_resumo')}
Exclusões: {dados_processo.get('exclusoes', 'Nenhuma')}

INSTRUÇÃO EXTRA:
{instrucao_usuario if instrucao_usuario else 'Siga o padrão formal e jurídico rigoroso.'}

RESPOSTA (Apenas o texto da seção, sem introduções):
"""
        try:
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            return f"Erro na geração: {str(e)}"

    def refinar_texto(self, texto_atual, pedido_alteracao):
        if not self.model:
            return "ERRO: Chave API não configurada ou biblioteca ausente."
        prompt = f"""Texto Original:
"{texto_atual}"

Solicitação de Ajuste:
"{pedido_alteracao}"

Reescreva o texto aplicando o ajuste, mantendo o tom jurídico.
"""
        response = self.model.generate_content(prompt)
        return response.text