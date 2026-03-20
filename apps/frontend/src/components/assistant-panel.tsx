"use client";

import { FormEvent, useMemo, useState } from "react";

import { api } from "@/lib/api";
import { AssistantAnswer, DocumentSummaryResponse } from "@/lib/types";

type ChatMessage = {
  role: "user" | "assistant";
  text: string;
  payload?: AssistantAnswer;
};

const MODULES = [
  { value: "transversal", label: "Transversal" },
  { value: "contratos", label: "Contratos" },
  { value: "proveedores", label: "Proveedores" },
  { value: "planificacion", label: "Planificación" }
];

export function AssistantPanel() {
  const [question, setQuestion] = useState("¿Qué riesgos y vencimientos tengo hoy en contratos y proveedores?");
  const [selectedModule, setSelectedModule] = useState("transversal");
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [loading, setLoading] = useState(false);

  const [docTitle, setDocTitle] = useState("Borrador Contrato Mantenimiento Planta");
  const [docContent, setDocContent] = useState(
    "El contrato expira en noviembre de 2026. Incluye multa por incumplimiento y garantías financieras obligatorias."
  );
  const [docSummary, setDocSummary] = useState<DocumentSummaryResponse | null>(null);

  const moduleForApi = useMemo(() => (selectedModule === "transversal" ? undefined : selectedModule), [selectedModule]);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setMessages((prev) => [...prev, { role: "user", text: question }]);
    try {
      const result = await api.askAssistant(question, moduleForApi);
      setMessages((prev) => [...prev, { role: "assistant", text: result.answer, payload: result }]);
    } finally {
      setLoading(false);
    }
  }

  async function onSummarizeDocument(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const result = await api.summarizeDocument(docTitle, docContent);
      setDocSummary(result);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="card" style={{ display: "grid", gap: "1rem" }}>
      <h3>Asistente IA transversal</h3>

      <form onSubmit={onSubmit} style={{ display: "grid", gap: "0.6rem" }}>
        <label>
          Módulo
          <select value={selectedModule} onChange={(e) => setSelectedModule(e.target.value)} style={{ marginLeft: "0.5rem" }}>
            {MODULES.map((module) => (
              <option key={module.value} value={module.value}>
                {module.label}
              </option>
            ))}
          </select>
        </label>
        <input value={question} onChange={(e) => setQuestion(e.target.value)} style={{ padding: "0.65rem" }} />
        <button type="submit" disabled={loading}>
          {loading ? "Analizando..." : "Preguntar"}
        </button>
      </form>

      <div style={{ display: "grid", gap: "0.6rem" }}>
        {messages.map((message, idx) => (
          <article key={`${message.role}-${idx}`} className="card" style={{ background: message.role === "user" ? "#f1f5f9" : "#ffffff" }}>
            <strong>{message.role === "user" ? "Usuario" : "SGAI Copilot"}</strong>
            <p>{message.text}</p>

            {message.payload && (
              <div style={{ display: "grid", gap: "0.5rem" }}>
                <p><strong>Origen:</strong> {message.payload.source}</p>

                <div>
                  <strong>Respuesta por módulo</strong>
                  {message.payload.module_responses.map((module) => (
                    <div key={module.module} style={{ marginTop: "0.35rem" }}>
                      <span className="badge">{module.module}</span>
                      <p style={{ margin: "0.3rem 0" }}>{module.summary}</p>
                      <ul>
                        {module.findings.map((finding) => (
                          <li key={finding}>{finding}</li>
                        ))}
                      </ul>
                    </div>
                  ))}
                </div>

                <div>
                  <strong>Riesgos detectados</strong>
                  <ul>
                    {message.payload.detected_risks.map((risk) => (
                      <li key={risk}>{risk}</li>
                    ))}
                  </ul>
                </div>

                <div>
                  <strong>Vencimientos detectados</strong>
                  <ul>
                    {message.payload.detected_expirations.map((expiration) => (
                      <li key={expiration}>{expiration}</li>
                    ))}
                  </ul>
                </div>

                <div>
                  <strong>Acciones sugeridas</strong>
                  <ul>
                    {message.payload.suggested_actions.map((action) => (
                      <li key={action}>{action}</li>
                    ))}
                  </ul>
                </div>
              </div>
            )}
          </article>
        ))}
      </div>

      <hr />

      <section>
        <h4>Resumen de documentos</h4>
        <form onSubmit={onSummarizeDocument} style={{ display: "grid", gap: "0.6rem" }}>
          <input value={docTitle} onChange={(e) => setDocTitle(e.target.value)} placeholder="Título documento" />
          <textarea value={docContent} onChange={(e) => setDocContent(e.target.value)} rows={5} />
          <button type="submit" disabled={loading}>
            {loading ? "Resumiendo..." : "Resumir documento"}
          </button>
        </form>

        {docSummary && (
          <article className="card" style={{ marginTop: "0.8rem" }}>
            <h5 style={{ marginTop: 0 }}>{docSummary.title}</h5>
            <p>{docSummary.summary}</p>

            <strong>Puntos clave</strong>
            <ul>
              {docSummary.key_points.map((point) => (
                <li key={point}>{point}</li>
              ))}
            </ul>

            <strong>Riesgos</strong>
            <ul>
              {docSummary.risks.map((risk) => (
                <li key={risk}>{risk}</li>
              ))}
            </ul>

            <strong>Acciones</strong>
            <ul>
              {docSummary.actions.map((action) => (
                <li key={action}>{action}</li>
              ))}
            </ul>
          </article>
        )}
      </section>
    </section>
  );
}
