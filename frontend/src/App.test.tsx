import { fireEvent, render, screen } from "@testing-library/react";
import { describe, expect, it, vi } from "vitest";
import App from "./App";

describe("Accueil", () => {
  it("affiche le projet, l’avertissement médical et l’état réel de l’API", async () => {
    vi.stubGlobal(
      "fetch",
      vi.fn().mockResolvedValue(new Response(JSON.stringify({ status: "ok" }))),
    );

    render(<App />);

    expect(
      screen.getByRole("heading", { name: "MedSignal Vision AI" }),
    ).toBeInTheDocument();
    expect(screen.getByText(/Non validé cliniquement/)).toBeInTheDocument();
    expect(await screen.findByText("API opérationnelle")).toBeInTheDocument();
  });

  it("signale une API indisponible et permet une nouvelle vérification", async () => {
    const fetchMock = vi
      .fn()
      .mockRejectedValueOnce(new Error("Connection refused"))
      .mockResolvedValueOnce(new Response(JSON.stringify({ status: "ok" })));
    vi.stubGlobal("fetch", fetchMock);

    render(<App />);

    expect(await screen.findByText("API indisponible")).toBeInTheDocument();
    fireEvent.click(
      screen.getByRole("button", { name: "Actualiser l’état de l’API" }),
    );
    expect(await screen.findByText("API opérationnelle")).toBeInTheDocument();
  });
});
