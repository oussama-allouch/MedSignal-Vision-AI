import {
  Activity,
  ArrowDownRight,
  ArrowUpRight,
  BookOpen,
  FlaskConical,
  Info,
  Layers3,
  LayoutDashboard,
  RefreshCw,
  ScanLine,
  ShieldCheck,
  Waves,
} from "lucide-react";
import { useEffect, useState } from "react";

type HealthState = "loading" | "online" | "offline";

const researchAreas = [
  {
    icon: Waves,
    title: "Traitement du signal",
    description: "Filtrage spatial, analyse de Fourier, bruit et restauration.",
  },
  {
    icon: ScanLine,
    title: "Imagerie médicale",
    description:
      "Exploration des IRM FLAIR, normalisation et amélioration du contraste.",
  },
  {
    icon: Layers3,
    title: "Segmentation cérébrale",
    description:
      "Comparaison des méthodes classiques, U-Net et U-Net avec ResNet34.",
  },
];

const disclaimer =
  "Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques.";

function HealthStatus() {
  const [state, setState] = useState<HealthState>("loading");
  const [attempt, setAttempt] = useState(0);

  useEffect(() => {
    const controller = new AbortController();

    async function checkHealth() {
      try {
        const response = await fetch("/api/v1/health", {
          signal: controller.signal,
        });
        if (!response.ok) throw new Error("API indisponible");
        const data: unknown = await response.json();
        if (
          typeof data !== "object" ||
          data === null ||
          !("status" in data) ||
          data.status !== "ok"
        ) {
          throw new Error("Réponse inattendue");
        }
        setState("online");
      } catch {
        if (!controller.signal.aborted) setState("offline");
      }
    }

    void checkHealth();
    return () => controller.abort();
  }, [attempt]);

  function retry() {
    setState("loading");
    setAttempt((previous) => previous + 1);
  }

  const labels = {
    loading: "Vérification de l’API…",
    online: "API opérationnelle",
    offline: "API indisponible",
  };

  return (
    <div className="rounded-xl border border-slate-200 bg-white px-5 py-4">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <div>
          <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
            État du système
          </p>
          <div
            role="status"
            className="mt-2 flex items-center gap-2 text-sm font-semibold"
          >
            <span
              aria-hidden="true"
              className={
                "size-2.5 rounded-full " +
                (state === "online"
                  ? "bg-teal-600"
                  : state === "offline"
                    ? "bg-amber-500"
                    : "bg-slate-400")
              }
            />
            {labels[state]}
          </div>
        </div>
        <button
          type="button"
          onClick={retry}
          disabled={state === "loading"}
          aria-label="Actualiser l’état de l’API"
          title="Actualiser l’état de l’API"
          className="grid size-10 place-items-center rounded-lg border border-slate-200 text-slate-600 hover:bg-slate-100 disabled:opacity-40"
        >
          <RefreshCw size={17} aria-hidden="true" />
        </button>
      </div>
    </div>
  );
}

export default function App() {
  return (
    <div className="min-h-screen md:flex">
      <aside className="bg-navy-950 text-white md:sticky md:top-0 md:flex md:h-screen md:w-64 md:shrink-0 md:flex-col">
        <a href="#accueil" className="flex items-center gap-3 px-6 py-7">
          <span className="grid size-11 place-items-center rounded-xl bg-teal-600">
            <Activity size={25} aria-hidden="true" />
          </span>
          <span>
            <span className="block text-lg font-bold tracking-tight">
              MedSignal
            </span>
            <span className="block text-xs font-medium tracking-wide text-slate-300">
              VISION AI
            </span>
          </span>
        </a>
        <nav
          aria-label="Navigation principale"
          className="flex flex-wrap gap-2 px-4 pb-5 md:flex-col"
        >
          <a
            href="#accueil"
            className="flex items-center gap-2 rounded-lg bg-white/10 px-3 py-3 text-sm font-semibold"
          >
            <LayoutDashboard size={18} aria-hidden="true" /> Accueil
          </a>
          <a
            href="#methodologie"
            className="flex items-center gap-2 rounded-lg px-3 py-3 text-sm text-slate-300 hover:bg-white/10 hover:text-white"
          >
            <FlaskConical size={18} aria-hidden="true" /> Méthodologie
          </a>
          <a
            href="/docs"
            className="flex items-center gap-2 rounded-lg px-3 py-3 text-sm text-slate-300 hover:bg-white/10 hover:text-white"
          >
            <BookOpen size={18} aria-hidden="true" /> API
          </a>
        </nav>
        <div className="hidden border-t border-white/10 px-6 py-6 text-xs leading-relaxed text-slate-400 md:mt-auto md:block">
          FST Tanger
          <br />
          Master IA et Science des Données
        </div>
      </aside>
      <main id="accueil" className="min-w-0 flex-1">
        <header className="border-b border-slate-200 bg-white px-5 py-4 sm:px-9">
          <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-2">
            <p className="text-sm font-medium text-slate-600">
              Espace de recherche
            </p>
            <span className="rounded-full bg-teal-50 px-3 py-1 text-xs font-semibold text-teal-700">
              Jour 01 · Initialisation
            </span>
          </div>
        </header>
        <div className="mx-auto max-w-6xl space-y-8 px-5 py-8 sm:px-9 sm:py-10">
          <section className="rounded-2xl bg-navy-900 px-7 py-9 text-white sm:px-10 sm:py-12">
            <p className="mb-4 flex items-center gap-2 text-sm font-medium text-teal-200">
              <FlaskConical size={17} aria-hidden="true" /> Projet de recherche
              académique
            </p>
            <h1 className="max-w-2xl text-4xl font-bold leading-tight tracking-tight sm:text-5xl">
              MedSignal Vision AI
            </h1>
            <p className="mt-5 max-w-2xl text-base leading-relaxed text-slate-200 sm:text-lg">
              Traitement du signal et des images médicales, amélioration des IRM
              et segmentation des tumeurs cérébrales par Deep Learning.
            </p>
            <a
              href="#methodologie"
              className="mt-7 inline-flex items-center gap-2 rounded-lg bg-teal-700 px-5 py-3 text-sm font-semibold text-white hover:bg-teal-800"
            >
              Découvrir la méthodologie{" "}
              <ArrowDownRight size={17} aria-hidden="true" />
            </a>
          </section>
          <div className="grid gap-5 lg:grid-cols-[1fr_320px]">
            <section className="rounded-xl border border-slate-200 bg-white p-6">
              <h2 className="text-lg font-semibold">Question de recherche</h2>
              <p className="mt-2 leading-relaxed text-slate-600">
                Dans quelle mesure les traitements d’image dans les domaines
                spatial et fréquentiel améliorent-ils les performances et la
                robustesse des modèles de segmentation des tumeurs cérébrales ?
              </p>
            </section>
            <div className="space-y-3">
              <HealthStatus />
              <a
                href="/docs"
                className="flex items-center justify-between gap-3 rounded-xl border border-slate-200 bg-white px-5 py-4 text-sm font-semibold text-teal-700 hover:bg-teal-50"
              >
                Documentation de l’API{" "}
                <ArrowUpRight size={17} aria-hidden="true" />
              </a>
            </div>
          </div>
          <section id="methodologie" className="scroll-mt-6">
            <div className="mb-4 flex items-center gap-2">
              <FlaskConical
                className="text-teal-700"
                size={21}
                aria-hidden="true"
              />
              <h2 className="text-xl font-semibold tracking-tight">
                Axes de recherche
              </h2>
            </div>
            <div className="grid gap-4 lg:grid-cols-3">
              {researchAreas.map(({ icon: Icon, title, description }) => (
                <article
                  key={title}
                  className="rounded-xl border border-slate-200 bg-white p-5"
                >
                  <span className="mb-4 grid size-11 place-items-center rounded-lg bg-teal-50 text-teal-700">
                    <Icon size={23} aria-hidden="true" />
                  </span>
                  <h3 className="font-semibold">{title}</h3>
                  <p className="mt-2 text-sm leading-relaxed text-slate-600">
                    {description}
                  </p>
                </article>
              ))}
            </div>
            <p className="mt-4 flex items-start gap-2 text-sm text-slate-600">
              <Info className="mt-0.5 shrink-0" size={16} aria-hidden="true" />
              Les algorithmes et les résultats expérimentaux seront intégrés au
              fil du projet.
            </p>
          </section>
          <footer className="space-y-4">
            <p className="flex items-start gap-3 rounded-lg border border-amber-200 bg-amber-50 p-4 text-sm leading-relaxed text-amber-900">
              <ShieldCheck
                className="mt-0.5 shrink-0"
                size={20}
                aria-hidden="true"
              />
              {disclaimer}
            </p>
            <p className="text-xs text-slate-500">
              Oussama Allouch · FST Tanger · MedSignal Vision AI
            </p>
          </footer>
        </div>
      </main>
    </div>
  );
}
