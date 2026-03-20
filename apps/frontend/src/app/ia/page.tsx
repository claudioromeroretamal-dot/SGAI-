import { AssistantPanel } from "@/components/assistant-panel";

export default function IaPage() {
  return (
    <section>
      <h1>Asistente IA transversal</h1>
      <p>
        Copiloto de abastecimiento para contratos y proveedores con detección de riesgos, vencimientos, resumen
        documental y sugerencia de acciones por módulo.
      </p>
      <AssistantPanel />
    </section>
  );
}
