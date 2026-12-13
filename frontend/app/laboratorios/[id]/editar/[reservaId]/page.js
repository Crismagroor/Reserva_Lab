
import Link from "next/link";
import { notFound } from "next/navigation";
import { getLaboratorios, getReservas } from "@/lib/api";
import ReservaEditarForm from "@/app/components/ReservaEditarForm";

export const instant = false;

export default async function EditarReservaPage({ params }) {
  const { id, reservaId } = await params;

  const laboratorios = await getLaboratorios();

  const laboratorio = laboratorios.find(
    (item) => item.id === Number(id)
  );

  if (!laboratorio) {
    notFound();
  }

  const reservas = await getReservas(id);

  const reserva = reservas.find(
    (item) => item.id === Number(reservaId)
  );

  if (!reserva) {
    notFound();
  }

  return (
    <main className="min-h-screen px-6 py-10">
      <div className="mx-auto max-w-3xl">
        <Link
          href={`/laboratorios/${id}`}
          className="mb-8 inline-flex items-center gap-2 rounded-lg bg-violet-600 px-6 py-3 font-semibold text-white shadow-md transition hover:bg-violet-700 hover:shadow-lg"
        >
          ← Voltar à agenda
        </Link>

        <h1 className="mb-2 text-3xl font-bold text-slate-800">
          Editar reserva
        </h1>

        <p className="mb-8 text-slate-600">
          Laboratório: {laboratorio.nome}
        </p>

        <ReservaEditarForm reserva={reserva} />
      </div>
    </main>
  );
}
