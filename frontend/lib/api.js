
const API_URL = "http://127.0.0.1:8000/api";

export async function getLaboratorios() {
  const resposta = await fetch(`${API_URL}/laboratorios/`, {
    cache: "no-store",
  });

  if (!resposta.ok) {
    throw new Error("Não rolou carregar os laboratórios.");
  }

  return resposta.json();
}

export async function getReservas(laboratorioId, data) {
  const parametros = new URLSearchParams({
    laboratorio: laboratorioId.toString(),
  });

  if (data) {
    parametros.append("data", data);
  }

  const resposta = await fetch(
    `${API_URL}/reservas/?${parametros.toString()}`,
    {
      cache: "no-store",
    }
  );

  if (!resposta.ok) {
    throw new Error("Não rolou carregar as reservas.");
  }

  return resposta.json();
}