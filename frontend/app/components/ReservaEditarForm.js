
"use client";

import { useActionState } from "react";
import { editarReserva } from "../actions";

const estadoInicial = {
  success: false,
  message: "",
  errors: {},
  values: {},
};

export default function ReservaEditarForm({ reserva }) {
  const [estado, formAction, pendente] = useActionState(
    editarReserva,
    estadoInicial
  );

  const valores = {
    responsavel: estado.values.responsavel ?? reserva.responsavel,
    finalidade: estado.values.finalidade ?? reserva.finalidade,
    data: estado.values.data ?? reserva.data,
    hora_inicio: estado.values.hora_inicio ?? reserva.hora_inicio.slice(0, 5),
    hora_fim: estado.values.hora_fim ?? reserva.hora_fim.slice(0, 5),
  };

  return (
    <form action={formAction} className="mt-6 space-y-5 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
      <input type="hidden" name="id" value={reserva.id} />
      <input type="hidden" name="laboratorio" value={reserva.laboratorio} />

      <div>
        <label htmlFor={`responsavel-${reserva.id}`} className="mb-2 block font-medium text-slate-700">
          Responsável
        </label>
        <input
          type="text"
          id={`responsavel-${reserva.id}`}
          name="responsavel"
          required
          maxLength={100}
          defaultValue={valores.responsavel}
          key={`responsavel-${reserva.id}-${estado.values.responsavel ?? "original"}`}
          className="w-full rounded-lg border border-slate-300 px-4 py-2"
        />
        {estado.errors.responsavel && (
          <p className="mt-1 text-sm text-red-600">
            {estado.errors.responsavel.join(" ")}
          </p>
        )}
      </div>

      <div>
        <label htmlFor={`finalidade-${reserva.id}`} className="mb-2 block font-medium text-slate-700">
          Finalidade
        </label>
        <input
          type="text"
          id={`finalidade-${reserva.id}`}
          name="finalidade"
          required
          maxLength={200}
          defaultValue={valores.finalidade}
          key={`finalidade-${reserva.id}-${estado.values.finalidade ?? "original"}`}
          className="w-full rounded-lg border border-slate-300 px-4 py-2"
        />
        {estado.errors.finalidade && (
          <p className="mt-1 text-sm text-red-600">
            {estado.errors.finalidade.join(" ")}
          </p>
        )}
      </div>

      <div>
        <label htmlFor={`data-${reserva.id}`} className="mb-2 block font-medium text-slate-700">
          Data
        </label>
        <input
          type="date"
          id={`data-${reserva.id}`}
          name="data"
          required
          defaultValue={valores.data}
          key={`data-${reserva.id}-${estado.values.data ?? "original"}`}
          className="w-full rounded-lg border border-slate-300 px-4 py-2"
        />
        {estado.errors.data && (
          <p className="mt-1 text-sm text-red-600">
            {estado.errors.data.join(" ")}
          </p>
        )}
      </div>

      <div className="grid gap-5 sm:grid-cols-2">
        <div>
          <label htmlFor={`inicio-${reserva.id}`} className="mb-2 block font-medium text-slate-700">
            Horário inicial
          </label>
          <input
            type="time"
            id={`inicio-${reserva.id}`}
            name="hora_inicio"
            required
            defaultValue={valores.hora_inicio}
            key={`inicio-${reserva.id}-${estado.values.hora_inicio ?? "original"}`}
            className="w-full rounded-lg border border-slate-300 px-4 py-2"
          />
          {estado.errors.hora_inicio && (
            <p className="mt-1 text-sm text-red-600">
              {estado.errors.hora_inicio.join(" ")}
            </p>
          )}
        </div>

        <div>
          <label htmlFor={`fim-${reserva.id}`} className="mb-2 block font-medium text-slate-700">
            Horário final
          </label>
          <input
            type="time"
            id={`fim-${reserva.id}`}
            name="hora_fim"
            required
            defaultValue={valores.hora_fim}
            key={`fim-${reserva.id}-${estado.values.hora_fim ?? "original"}`}
            className="w-full rounded-lg border border-slate-300 px-4 py-2"
          />
          {estado.errors.hora_fim && (
            <p className="mt-1 text-sm text-red-600">
              {estado.errors.hora_fim.join(" ")}
            </p>
          )}
        </div>
      </div>

      {estado.message && (
        <p className="text-sm text-red-600">{estado.message}</p>
      )}

      {estado.errors.non_field_errors && (
        <p className="text-sm text-red-600">
          {estado.errors.non_field_errors.join(" ")}
        </p>
      )}

      <button
        type="submit"
        disabled={pendente}
        className="rounded-lg bg-blue-600 px-5 py-3 font-medium text-white hover:bg-blue-700 disabled:opacity-50"
      >
        {pendente ? "Salvando..." : "Salvar alterações"}
      </button>
    </form>
  );
}
