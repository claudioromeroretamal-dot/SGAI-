import "./globals.css";

import { Sidebar } from "@/components/sidebar";
import { Topbar } from "@/components/topbar";

export const metadata = {
  title: "SGAI Plataforma",
  description: "Sistema de gestión de abastecimiento y contratos con IA"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es">
      <body>
        <div className="layout">
          <Sidebar />
          <main className="main">
            <Topbar />
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}
