// FIXTURE: a deliberately generic Tailwind/React hero used to test scan_design.py.
export function Hero() {
  return (
    <section className="relative overflow-hidden bg-gradient-to-br from-indigo-600 via-purple-600 to-pink-500 text-center py-32">
      <div className="absolute -top-24 -left-24 h-96 w-96 rounded-full bg-purple-400 blur-3xl opacity-40" />
      <h1 className="text-6xl font-extrabold bg-gradient-to-r from-violet-200 to-white bg-clip-text text-transparent">
        Build faster with AI
      </h1>
      <div className="mt-8 flex justify-center gap-4">
        <a className="rounded-full bg-white px-6 py-3 text-indigo-600 shadow-lg outline-none">Get started</a>
        <a className="rounded-full border border-white/30 px-6 py-3 backdrop-blur-md">Learn more</a>
      </div>
      <div className="mt-24 grid grid-cols-3 gap-6">
        <div className="card rounded-2xl bg-white/10 p-[27px] shadow-xl backdrop-blur-lg">Fast</div>
        <div className="card rounded-2xl bg-white/10 p-[27px] shadow-xl backdrop-blur-lg">Secure</div>
        <div className="card rounded-2xl bg-white/10 p-[27px] shadow-xl backdrop-blur-lg">Smart</div>
      </div>
    </section>
  );
}
