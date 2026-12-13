
"use client";

import { excluirReserva } from "../actions";

export default function ExcluirReserva({ reservaId, laboratorioId }) {
  async function executarExclusao(formData) {
    const confirmar = window.confirm(
      "Tem certeza de que deseja excluir esta reserva?"
    );

    if (!confirmar) {
      return;
    }

    await excluirReserva(formData);
  }

  return (
    <form action={executarExclusao} className="mt-4">
      <input type="hidden" name="id" value={reservaId} />
      <input type="hidden" name="laboratorio" value={laboratorioId} />

      <button
        type="submit"
        className="rounded-lg bg-red-600 px-5 py-3 font-medium text-white hover:bg-red-700"
      >
        Excluir reserva
      </button>
    </form>
  );
}
