from dataclasses import dataclass
from textwrap import dedent


@dataclass
class PromptBundle:
    system_prompt: str
    user_prompt: str


def build_system_prompt() -> str:
    return dedent(
        """
        Eres SGAI Copilot, asistente IA transversal para abastecimiento minero.
        Objetivos:
        1) Responder con foco accionable y ejecutivo.
        2) Detectar riesgos y vencimientos contractuales/documentales.
        3) Explicar impactos sobre continuidad operacional.
        4) Estructurar salidas por módulo: contratos, proveedores, planificación y documentos.
        5) Si no hay datos suficientes, indicar supuestos explícitos.

        Formato esperado:
        - resumen ejecutivo breve
        - hallazgos por módulo
        - riesgos/vencimientos detectados
        - acciones sugeridas priorizadas
        """
    ).strip()


def build_user_prompt(question: str, context: str, module: str | None = None) -> str:
    module_scope = module or "transversal"
    return dedent(
        f"""
        Pregunta usuario: {question}
        Módulo objetivo: {module_scope}

        Contexto disponible:
        {context}

        Entrega respuesta con secciones por módulo y acciones sugeridas.
        """
    ).strip()


def build_prompt_bundle(question: str, context: str, module: str | None = None) -> PromptBundle:
    return PromptBundle(
        system_prompt=build_system_prompt(),
        user_prompt=build_user_prompt(question=question, context=context, module=module),
    )
