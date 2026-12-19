import { expect, test } from "@playwright/test";

test("la page d’accueil communique avec le backend", async ({ page }) => {
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "MedSignal Vision AI" }),
  ).toBeVisible();
  await expect(page.getByRole("status")).toHaveText("API opérationnelle");
  await expect(page.getByText(/Non validé cliniquement/)).toBeVisible();
  await page.getByRole("link", { name: "Découvrir la méthodologie" }).click();
  await expect(page).toHaveURL(/#methodologie$/);
  await expect(
    page.getByRole("heading", { name: "Axes de recherche" }),
  ).toBeVisible();
});
