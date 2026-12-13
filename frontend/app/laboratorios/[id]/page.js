
import Link from "next/link";
import { getLaboratorios, getReservas } from "@/lib/api";
import { notFound } from "next/navigation";
import ReservaForm from "@/app/components/ReservaForm";
import ExcluirReserva from "@/app/components/ExcluirReserva";

export const instant = false;

export default async function LaboratorioPage({ params, searchParams }) {
    const { id } = await params;
    const { data } = await searchParams;

    const laboratorios = await getLaboratorios();
    const laboratorio = laboratorios.find(
        (item) => item.id === Number(id)
    );

    if (!laboratorio) {
        notFound();
    }

    const reservas = await getReservas(id, data);

    const reservasAgrupadas = reservas.reduce((grupos, reserva) => {
        if (!grupos[reserva.data]) {
            grupos[reserva.data] = [];
        }

        grupos[reserva.data].push(reserva);
        return grupos;
    }, {});

    const datasOrdenadas = Object.keys(reservasAgrupadas).sort();

    return (
        <main className="min-h-screen px-6 py-10">
            <div className="mx-auto max-w-6xl">

                <Link
                    href="/"
                    className="mb-8 inline-flex items-center gap-2 rounded-lg bg-violet-600 px-6 py-3 font-semibold text-white shadow-md transition hover:bg-violet-700 hover:shadow-lg"
                >
                    ← Voltar aos laboratórios
                </Link>

                <h1 className="text-3xl font-bold text-slate-800">
                    {laboratorio.nome}
                </h1>

                <p className="mt-2 text-slate-600">
                    Bloco: {laboratorio.bloco}
                </p>

                <p className="mt-1 text-slate-600">
                    Capacidade: {laboratorio.capacidade} pessoas
                </p>

                <section className="mt-10">
                    <h2 className="mb-6 text-2xl font-semibold text-slate-800">
                        Reservas
                    </h2>

                    <form method="GET" className="mb-6 flex flex-wrap items-end gap-4">
                        <div>
                            <label
                                htmlFor="data"
                                className="mb-2 block text-sm font-medium text-slate-700"
                            >
                                Filtrar por data
                            </label>

                            <input
                                type="date"
                                id="data"
                                name="data"
                                defaultValue={data || ""}
                                className="rounded-lg border border-slate-300 px-4 py-2"
                            />
                        </div>

                        <button
                            type="submit"
                            className="rounded-lg bg-blue-600 px-5 py-2 text-white hover:bg-blue-700"
                        >
                            Filtrar
                        </button>

                        <a
                            href={`/laboratorios/${id}`}
                            className="rounded-lg border border-slate-300 px-5 py-2 text-slate-700 hover:bg-slate-100"
                        >
                            Limpar
                        </a>
                    </form>

                    {reservas.length === 0 ? (
                        <p className="text-slate-600">
                            Nenhuma reserva encontrada para este laboratório.
                        </p>
                    ) : (
                        <div className="space-y-10">
                            {datasOrdenadas.map((dataReserva) => (
                                <section key={dataReserva}>
                                    <h3 className="mb-4 text-xl font-semibold text-slate-800">
                                        {dataReserva.split("-").reverse().join("/")}
                                    </h3>

                                    <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
                                        {reservasAgrupadas[dataReserva].map((reserva) => (
                                            <article
                                                key={reserva.id}
                                                className="rounded-xl border border-slate-200 bg-white p-6 shadow-sm"
                                            >
                                                <p className="font-semibold text-slate-800">
                                                    {reserva.finalidade}
                                                </p>

                                                <p className="mt-2 text-slate-600">
                                                    Responsável: {reserva.responsavel}
                                                </p>

                                                <p className="mt-1 text-slate-600">
                                                    Horário: {reserva.hora_inicio} às {reserva.hora_fim}
                                                </p>

                                                <Link
                                                    href={`/laboratorios/${laboratorio.id}/editar/${reserva.id}`}
                                                    className="mt-6 inline-block rounded-lg bg-blue-600 px-5 py-2 text-white hover:bg-blue-700"
                                                >
                                                    Editar reserva
                                                </Link>

                                                <ExcluirReserva
                                                    reservaId={reserva.id}
                                                    laboratorioId={laboratorio.id}
                                                />
                                            </article>
                                        ))}
                                    </div>
                                </section>
                            ))}
                        </div>
                    )}
                </section>

                <section className="mt-12">
                    <h2 className="mb-2 text-2xl font-semibold text-slate-800">
                        Nova reserva
                    </h2>

                    <p className="mb-6 text-slate-600">
                        Preencha os dados para reservar este laboratório.
                    </p>

                    <ReservaForm laboratorioId={laboratorio.id} />
                </section>
            </div>
        </main>
    );
}
