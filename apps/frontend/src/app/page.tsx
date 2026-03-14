import Link from "next/link";

import { modules } from "@/lib/modules";

export default function HomePage() {
  return (
    <section>
      <h1>Inicio</h1>
      <p>Selecciona un módulo para comenzar la gestión de abastecimiento y contratos.</p>
      <div className="card-grid" style={{ marginTop: "1rem" }}>
        {modules.map((module) => (
          <article className="card" key={module.href}>
            <h3 style={{ marginTop: 0 }}>{module.label}</h3>
            <p>{module.description}</p>
            <Link href={module.href} className="badge">
              Ir al módulo
            </Link>
          </article>
        ))}
      </div>
    </section>
  );
}
