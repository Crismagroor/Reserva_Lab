
"use client";

export default function Error({ error, reset }) {
  return (
    <main className="flex min-h-screen items-center justify-center px-6">
      <div className="max-w-md text-center">
        <h1 className="text-3xl font-bold text-slate-800">
          Algo deu errado!
        </h1>

        <p className="mt-3 text-slate-600">
          Não foi possível carregar as informações. Tente novamente.
        </p>

        <button
          onClick={() => reset()}
          className="mt-6 rounded-lg bg-blue-600 px-5 py-3 text-white hover:bg-blue-700"
        >
          Tentar novamente
        </button>
      </div>
    </main>
  );
}
