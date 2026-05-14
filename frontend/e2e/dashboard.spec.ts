import { expect, test } from "@playwright/test";

test("renders the scientific dashboard and filters target data", async ({ page }) => {
  await page.goto("/");

  await expect(page.getByRole("heading", { name: "AstroBio Target Intelligence" })).toBeVisible();
  await expect(page.getByText("237 ranked targets")).toBeVisible();
  await expect(page.getByRole("table", { name: "Ranked exoplanet targets" })).toBeVisible();

  await page.getByPlaceholder("Planet or host star").fill("Proxima");
  await expect(page.getByText("Proxima Cen b").first()).toBeVisible();
  await expect(page).toHaveURL(/q=Proxima/);
});

test("renders a nonblank stellar canvas on desktop", async ({ page }, testInfo) => {
  test.skip(testInfo.project.name !== "chromium-desktop", "Canvas pixel check runs on desktop.");

  await page.goto("/");
  const canvas = page.locator("canvas").first();
  await expect(canvas).toBeVisible();

  const box = await canvas.boundingBox();
  expect(box?.width ?? 0).toBeGreaterThanOrEqual(300);
  expect(box?.height ?? 0).toBeGreaterThanOrEqual(300);

  const hasPixels = await canvas.evaluate((node) => {
    const canvasNode = node as HTMLCanvasElement;
    const gl = canvasNode.getContext("webgl2") ?? canvasNode.getContext("webgl");
    if (!gl) {
      return false;
    }
    const width = Math.min(gl.drawingBufferWidth, 96);
    const height = Math.min(gl.drawingBufferHeight, 96);
    const pixels = new Uint8Array(width * height * 4);
    gl.readPixels(0, 0, width, height, gl.RGBA, gl.UNSIGNED_BYTE, pixels);
    for (let index = 0; index < pixels.length; index += 4) {
      if (pixels[index] + pixels[index + 1] + pixels[index + 2] > 12) {
        return true;
      }
    }
    return false;
  });

  expect(hasPixels).toBe(true);
});

test("keeps the main document within the mobile viewport", async ({ page }) => {
  await page.goto("/");

  const hasNoDocumentOverflow = await page.evaluate(
    () => document.documentElement.scrollWidth <= window.innerWidth + 1,
  );
  expect(hasNoDocumentOverflow).toBe(true);
  await expect(page.getByRole("heading", { name: "Ranked target board" })).toBeVisible();
});
