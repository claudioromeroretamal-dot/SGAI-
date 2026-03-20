from __future__ import annotations

from datetime import date

from sqlalchemy.orm import Session

from app.ai.openai_client import OpenAIClient
from app.ai.prompts import build_prompt_bundle
from app.models.contract import ContractModel
from app.models.supplier import SupplierModel
from app.models.supplier_document import SupplierDocumentModel
from app.schemas.ai import AssistantAnswer, DocumentSummaryResponse, ModuleAnswer


class AssistantService:
    def __init__(self) -> None:
        self.openai_client = OpenAIClient()

    def ask(self, db: Session, question: str, module: str | None = None) -> AssistantAnswer:
        contracts = db.query(ContractModel).all()
        suppliers = db.query(SupplierModel).all()
        supplier_docs = db.query(SupplierDocumentModel).all()

        risks = self._detect_risks(contracts=contracts, suppliers=suppliers, documents=supplier_docs)
        expirations = self._detect_expirations(contracts=contracts)
        module_answers = self._build_module_answers(contracts, suppliers, risks, expirations)
        suggested_actions = self._suggest_actions(risks=risks, expirations=expirations)

        context = self._build_context(contracts, suppliers, risks, expirations)
        prompt = build_prompt_bundle(question=question, context=context, module=module)

        if self.openai_client.is_enabled():
            ai_answer = self.openai_client.complete(prompt.system_prompt, prompt.user_prompt)
            return AssistantAnswer(
                answer=ai_answer,
                module_responses=module_answers if module is None else [m for m in module_answers if m.module == module],
                detected_risks=risks,
                detected_expirations=expirations,
                suggested_actions=suggested_actions,
                source="openai",
            )

        fallback = self._fallback_answer(question=question, risks=risks, expirations=expirations)
        return AssistantAnswer(
            answer=fallback,
            module_responses=module_answers if module is None else [m for m in module_answers if m.module == module],
            detected_risks=risks,
            detected_expirations=expirations,
            suggested_actions=suggested_actions,
            source="rule-engine",
        )

    def summarize_document(self, title: str, content: str) -> DocumentSummaryResponse:
        snippet = " ".join(content.split())
        short = (snippet[:420] + "...") if len(snippet) > 420 else snippet

        risks: list[str] = []
        lowered = content.lower()
        if "penal" in lowered or "multa" in lowered:
            risks.append("Se identifican cláusulas punitivas que podrían afectar costo del contrato")
        if "venc" in lowered or "expira" in lowered:
            risks.append("El documento menciona hitos de vencimiento que requieren seguimiento")
        if "garant" in lowered:
            risks.append("Existen obligaciones de garantías que deben validarse documentalmente")

        if not risks:
            risks.append("No se detectaron riesgos explícitos en la lectura inicial")

        key_points = [
            "Resumen automático preliminar para revisión contractual",
            "Extrae obligaciones, vencimientos y condiciones económicas",
            "Debe validarse con revisión legal antes de decisión final",
        ]

        actions = [
            "Validar cláusulas críticas con Contract Manager",
            "Registrar hitos de vencimiento en agenda de administración contractual",
            "Solicitar aclaraciones al proveedor si hay ambigüedades",
        ]

        return DocumentSummaryResponse(
            title=title,
            summary=short,
            key_points=key_points,
            risks=risks,
            actions=actions,
        )

    def _detect_expirations(self, contracts: list[ContractModel]) -> list[str]:
        today = date.today()
        findings: list[str] = []
        for contract in contracts:
            days = (contract.expiration_date - today).days
            if days <= 120:
                findings.append(
                    f"Contrato {contract.code} ({contract.title}) vence en {days} días (proveedor: {contract.supplier_name})"
                )
        return findings or ["No hay contratos con vencimiento en ventana crítica (<120 días)"]

    def _detect_risks(
        self,
        contracts: list[ContractModel],
        suppliers: list[SupplierModel],
        documents: list[SupplierDocumentModel],
    ) -> list[str]:
        findings: list[str] = []

        for contract in contracts:
            if "alerta" in contract.compliance_status.lower():
                findings.append(f"Contrato {contract.code} presenta alerta de cumplimiento documental")

        for supplier in suppliers:
            if supplier.risk_score >= 40:
                findings.append(
                    f"Proveedor {supplier.code} tiene riesgo alto ({supplier.risk_score}) y requiere plan de mitigación"
                )
            if supplier.esg_score <= 68:
                findings.append(f"Proveedor {supplier.code} bajo umbral ESG ({supplier.esg_score})")

        for doc in documents:
            if doc.status in {"Vencido", "Pendiente"}:
                findings.append(
                    f"Documento '{doc.document_name}' de {doc.supplier_code} en estado {doc.status}"
                )

        return findings or ["No se detectaron riesgos críticos en esta corrida"]

    def _build_module_answers(
        self,
        contracts: list[ContractModel],
        suppliers: list[SupplierModel],
        risks: list[str],
        expirations: list[str],
    ) -> list[ModuleAnswer]:
        contract_summary = (
            f"Se analizaron {len(contracts)} contratos con foco en vencimientos y cumplimiento documental."
        )
        supplier_summary = (
            f"Se analizaron {len(suppliers)} proveedores con foco en scoring ESG, riesgo y estatus documental."
        )

        return [
            ModuleAnswer(
                module="contratos",
                summary=contract_summary,
                findings=expirations[:3] + [r for r in risks if "Contrato" in r][:3],
            ),
            ModuleAnswer(
                module="proveedores",
                summary=supplier_summary,
                findings=[r for r in risks if "Proveedor" in r or "Documento" in r][:5],
            ),
        ]

    def _suggest_actions(self, risks: list[str], expirations: list[str]) -> list[str]:
        actions = [
            "Priorizar comité semanal de contratos próximos a vencimiento",
            "Disparar workflow documental en SharePoint/Power Automate para brechas pendientes",
            "Solicitar plan de mejora ESG y riesgo para proveedores sobre umbral",
            "Vincular alertas con dashboard ejecutivo en Power BI",
        ]

        if any("No hay contratos" in item for item in expirations):
            actions.append("Mantener monitoreo preventivo trimestral de vencimientos")

        if not risks:
            actions.append("Revisar integridad de fuentes antes de cerrar análisis")

        return actions

    def _build_context(
        self,
        contracts: list[ContractModel],
        suppliers: list[SupplierModel],
        risks: list[str],
        expirations: list[str],
    ) -> str:
        return (
            f"Contratos analizados: {len(contracts)}\n"
            f"Proveedores analizados: {len(suppliers)}\n"
            f"Riesgos detectados: {risks}\n"
            f"Vencimientos detectados: {expirations}"
        )

    def _fallback_answer(self, question: str, risks: list[str], expirations: list[str]) -> str:
        q = question.lower()
        if "document" in q or "resumen" in q:
            return "Puedo resumir documentos y destacar riesgos, vencimientos y acciones recomendadas."
        if "contrato" in q:
            return f"Detecté {len(expirations)} señales de vencimiento y riesgos contractuales asociados."
        if "proveedor" in q:
            return f"Detecté {len([r for r in risks if 'Proveedor' in r])} riesgos de proveedores relevantes."

        return (
            "Análisis transversal completado. Revisa hallazgos por módulo (contratos/proveedores), "
            "riesgos, vencimientos y acciones sugeridas."
        )
