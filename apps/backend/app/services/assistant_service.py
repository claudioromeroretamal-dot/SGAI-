from app.schemas.ai import AssistantAnswer


class AssistantService:
    def ask(self, question: str) -> AssistantAnswer:
        normalized = question.lower()

        if "contrato" in normalized:
            return AssistantAnswer(
                answer="Detecté contratos próximos a vencimiento y brechas documentales en proveedores críticos.",
                suggested_actions=[
                    "Priorizar renovación de contratos con vencimiento < 90 días",
                    "Solicitar anexos pendientes por SharePoint",
                    "Escalar riesgos altos al comité de abastecimiento",
                ],
            )

        if "proveedor" in normalized:
            return AssistantAnswer(
                answer="Hay proveedores con score ESG y financiero bajo umbral para categorías críticas.",
                suggested_actions=[
                    "Lanzar plan de desarrollo de proveedor",
                    "Abrir alternativa de licitación para continuidad operacional",
                ],
            )

        return AssistantAnswer(
            answer="Puedo ayudarte con planificación, evaluación de proveedores y administración contractual.",
            suggested_actions=[
                "Revisar pipeline de sourcing trimestral",
                "Consultar riesgo por categoría",
                "Identificar contratos en alerta",
            ],
        )
