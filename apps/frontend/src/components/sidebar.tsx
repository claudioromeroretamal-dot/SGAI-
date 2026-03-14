"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";

import { modules } from "@/lib/modules";

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="sidebar">
      <h2>SGAI Mining</h2>
      <p style={{ opacity: 0.8 }}>Gestión estratégica de abastecimiento</p>
      <nav>
        {modules.map((item) => {
          const isActive = pathname === item.href;
          return (
            <Link key={item.href} href={item.href} className={isActive ? "nav-link active" : "nav-link"}>
              <span>{item.label}</span>
            </Link>
          );
        })}
      </nav>
    </aside>
  );
}
