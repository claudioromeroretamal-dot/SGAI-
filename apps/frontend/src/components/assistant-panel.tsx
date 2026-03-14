"use client";

import { FormEvent, useState } from "react";

import { api } from "@/lib/api";

export function AssistantPanel() {
  const [question, setQuestion] = useState("¿Qué riesgos tengo en contratos críticos?");
  const [answer, setAnswer] = useState<string>("");
  const [actions, setActions] = useState<string[]>([]);
  const [loading, setLoading] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    try {
      const result = await api.askAssistant(question);
      setAnswer(result.answer);
      setActions(result.suggested_actions);
    } finally {
      setLoading(false);
    }
  }

  return (
    <section className="card">
      <h3>Asistente IA transversal</h3>
      <form onSubmit={onSubmit} style={{ display: "grid", gap: "0.6rem" }}>
        <input value={question} onChange={(e) => setQuestion(e.target.value)} style={{ padding: "0.65rem" }} />
        <button type="submit" disabled={loading}>
          {loading ? "Analizando..." : "Preguntar"}
        </button>
      </form>
      {answer && (
        <div style={{ marginTop: "1rem" }}>
          <p>{answer}</p>
          <ul>
            {actions.map((action) => (
              <li key={action}>{action}</li>
            ))}
          </ul>
        </div>
      )}
    </section>
  );
}
