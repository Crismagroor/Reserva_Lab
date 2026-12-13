export default function NotFound() {
  return (
    <main className="flex min-h-screen items-center justify-center px-6">
      <div className="text-center">
        <h1 className="text-3xl font-bold text-slate-800">
          Laboratório não encontrado
        </h1>

        <p className="mt-3 text-slate-600">
          O laboratório que você procura não existe.
        </p>

        <a
          href="/"
          className="mt-6 inline-block rounded-lg bg-blue-600 px-5 py-3 text-white hover:bg-blue-700"
        >
          Voltar para o início
        </a>
      </div>
    </main>
  );
}