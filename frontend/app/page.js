
import Link from "next/link";
import { getLaboratorios } from "@/lib/api";

export const instant = false;

export default async function Home() {
  const laboratorios = await getLaboratorios();

  return (
    <main className="min-h-screen px-6 py-10">
      <div className="mx-auto max-w-6xl">
        <header className="mb-10">
          <h1 className="text-3xl font-bold text-slate-800">
            ReservaLab
          </h1>
          <p className="mt-2 text-slate-600">
            Sistema de reservas dos laboratórios do campus.
          </p>
        </header>

        <section>
          <h2 className="mb-6 text-2xl font-semibold text-slate-800">
            Laboratórios disponíveis
          </h2>

          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {laboratorios.map((laboratorio) => (
              <Link
                key={laboratorio.id}
                href={`/laboratorios/${laboratorio.id}`}
                className="block rounded-xl border border-slate-200 bg-white p-6 shadow-sm transition hover:border-blue-400 hover:shadow-md"
              >
                <h3 className="text-lg font-semibold text-slate-800">
                  {laboratorio.nome}
                </h3>

                <p className="mt-3 text-slate-600">
                  Bloco: {laboratorio.bloco}
                </p>

                <p className="mt-1 text-slate-600">
                  Capacidade: {laboratorio.capacidade} pessoas
                </p>

                <p className="mt-4 font-medium text-blue-600">
                  Ver reservas →
                </p>
              </Link>
            ))}
          </div>
        </section>
      </div>
    </main>
  );
}
