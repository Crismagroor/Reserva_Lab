
export default function Loading() {
  return (
    <main className="flex min-h-screen items-center justify-center px-6">
      <div className="text-center">
        <div className="mx-auto h-12 w-12 animate-spin rounded-full border-4 border-slate-200 border-t-blue-600"></div>

        <p className="mt-4 text-slate-600">
          Carregando informações...
        </p>
      </div>
    </main>
  );
}
