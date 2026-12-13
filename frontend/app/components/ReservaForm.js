
"use client";

import { useActionState } from "react";
import { criarReserva } from "../actions";

const estadoInicial = {
  success: false,
  message: "",
  errors: {},
  values: {},
};

export default function ReservaForm({ laboratorioId }) {
  const [estado, formAction, pendente] = useActionState(
    criarReserva,
    estadoInicial
  );

  return (
    <form action={formAction} className="mt-8 space-y-5 rounded-xl border border-slate-200 bg-white p-6 shadow-sm">
      <input
        type="hidden"
        name="laboratorio"
        value={laboratorioId}
      />

      <div>
        <label htmlFor="responsavel" className="mb-2 block font-medium text-slate-700">
          Responsável
        </label>
        <input
          type="text"
          id="responsavel"
          name="responsavel"
          required
          maxLength={100}
          defaultValue={estado.values.responsavel || ""}
          className="w-full rounded-lg border border-slate-300 px-4 py-2"
        />
        {estado.errors.responsavel && (
          <p className="mt-1 text-sm text-red-600">
            {estado.errors.responsavel.join(" ")}
          </p>
        )}
      </div>

      <div>
        <label htmlFor="finalidade" className="mb-2 block font-medium text-slate-700">
          Finalidade
        </label>
        <input
          type="text"
          id="finalidade"
          name="finalidade"
          required
          maxLength={200}
          defaultValue={estado.values.finalidade || ""}
          className="w-full rounded-lg border border-slate-300 px-4 py-2"
        />
        {estado.errors.finalidade && (
          <p className="mt-1 text-sm text-red-600">
            {estado.errors.finalidade.join(" ")}
          </p>
        )}
      </div>

      <div>
        <label htmlFor="data" className="mb-2 block font-medium text-slate-700">
          Data
        </label>
        <input
          type="date"
          id="data"
          name="data"
          required
          defaultValue={estado.values.data || ""}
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
          <label htmlFor="hora_inicio" className="mb-2 block font-medium text-slate-700">
            Horário inicial
          </label>
          <input
            type="time"
            id="hora_inicio"
            name="hora_inicio"
            required
            defaultValue={estado.values.hora_inicio || ""}
            className="w-full rounded-lg border border-slate-300 px-4 py-2"
          />
          {estado.errors.hora_inicio && (
            <p className="mt-1 text-sm text-red-600">
              {estado.errors.hora_inicio.join(" ")}
            </p>
          )}
        </div>

        <div>
          <label htmlFor="hora_fim" className="mb-2 block font-medium text-slate-700">
            Horário final
          </label>
          <input
            type="time"
            id="hora_fim"
            name="hora_fim"
            required
            defaultValue={estado.values.hora_fim || ""}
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
        <p className="text-sm text-red-600">
          {estado.message}
        </p>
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
        {pendente ? "Enviando..." : "Criar reserva"}
      </button>
    </form>
  );
}
