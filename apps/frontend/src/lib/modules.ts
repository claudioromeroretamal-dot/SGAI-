export type ModuleItem = {
  href: string;
  label: string;
  description: string;
};

export const modules: ModuleItem[] = [
  { href: "/dashboard", label: "Dashboard", description: "Indicadores estratégicos corporativos." },
  { href: "/planificacion", label: "Planificación", description: "Pipeline y demanda de abastecimiento." },
  { href: "/proveedores", label: "Proveedores", description: "Homologación, riesgo y desempeño." },
  { href: "/contratos", label: "Contratos", description: "Gestión contractual y documental." },
  { href: "/ia", label: "Asistente IA", description: "Copiloto transversal de abastecimiento." }
];
