import { AssistantAnswer, Contract, PlanningItem, Supplier } from "@/lib/types";

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

async function getJson<T>(path: string): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, { cache: "no-store" });
  if (!res.ok) throw new Error(`API error ${res.status}`);
  return res.json() as Promise<T>;
}

export const api = {
  planning: () => getJson<PlanningItem[]>("/planning"),
  suppliers: () => getJson<Supplier[]>("/suppliers"),
  contracts: () => getJson<Contract[]>("/contracts"),
  askAssistant: async (question: string): Promise<AssistantAnswer> => {
    const res = await fetch(`${API_BASE}/ai/ask`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });
    if (!res.ok) throw new Error(`API error ${res.status}`);
    return (await res.json()) as AssistantAnswer;
  }
};
