
"use server";

import { redirect } from "next/navigation";

const API_URL = "http://127.0.0.1:8000/api";

export async function criarReserva(previousState, formData) {
  const valores = {
    laboratorio: formData.get("laboratorio"),
    responsavel: formData.get("responsavel"),
    finalidade: formData.get("finalidade"),
    data: formData.get("data"),
    hora_inicio: formData.get("hora_inicio"),
    hora_fim: formData.get("hora_fim"),
  };

  let resposta;

  try {
    resposta = await fetch(`${API_URL}/reservas/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(valores),
      cache: "no-store",
    });
  } catch {
    return {
      success: false,
      message: "Não foi possível conectar ao servidor.",
      errors: {},
      values: valores,
    };
  }

  let resultado = {};

  try {
    resultado = await resposta.json();
  } catch {
    resultado = {};
  }

  if (!resposta.ok) {
    return {
      success: false,
      message: "Não foi possível criar a reserva.",
      errors: resultado,
      values: valores,
    };
  }

  redirect(`/laboratorios/${valores.laboratorio}`);
}

export async function editarReserva(previousState, formData) {
  const id = formData.get("id");

  const valores = {
    laboratorio: formData.get("laboratorio"),
    responsavel: formData.get("responsavel"),
    finalidade: formData.get("finalidade"),
    data: formData.get("data"),
    hora_inicio: formData.get("hora_inicio"),
    hora_fim: formData.get("hora_fim"),
  };

  let resposta;

  try {
    resposta = await fetch(`${API_URL}/reservas/${id}/`, {
      method: "PUT",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(valores),
      cache: "no-store",
    });
  } catch {
    return {
      success: false,
      message: "Não foi possível conectar ao servidor.",
      errors: {},
      values: valores,
    };
  }

  let resultado = {};

  try {
    resultado = await resposta.json();
  } catch {
    resultado = {};
  }

  if (!resposta.ok) {
    return {
      success: false,
      message: "Não foi possível editar a reserva.",
      errors: resultado,
      values: valores,
    };
  }

  redirect(`/laboratorios/${valores.laboratorio}`);
}

export async function excluirReserva(formData) {
  const id = formData.get("id");
  const laboratorio = formData.get("laboratorio");

  try {
    const resposta = await fetch(`${API_URL}/reservas/${id}/`, {
      method: "DELETE",
      cache: "no-store",
    });

    if (!resposta.ok) {
      throw new Error("Não foi possível excluir a reserva.");
    }
  } catch {
    throw new Error("Não foi possível excluir a reserva.");
  }

  redirect(`/laboratorios/${laboratorio}`);
}
