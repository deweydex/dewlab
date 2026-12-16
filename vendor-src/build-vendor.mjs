/* Builds assets/vendor/ from the pinned packages in package.json.
 *
 * The output is committed to the repo. That is deliberate: GitHub Actions runs
 * build.py and nothing else, and an author previewing a tutorial locally
 * shouldn't need a Node toolchain either. Re-run `npm run build` only when a
 * pin here changes.
 */
import { build } from "esbuild";
import { cp, mkdir, readdir, readFile, rm, writeFile } from "node:fs/promises";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = join(here, "..", "assets", "vendor");

await rm(outDir, { recursive: true, force: true });
await mkdir(join(outDir, "fonts"), { recursive: true });

await build({
  entryPoints: [join(here, "codemirror-entry.js")],
  outfile: join(outDir, "codemirror.bundle.js"),
  bundle: true,
  format: "esm",
  minify: true,
  sourcemap: false,
  target: ["es2020"],
  legalComments: "none",
});

/* KaTeX: the stylesheet every built page links, plus a bundle of the renderer
 * itself, which the runtime imports only on pages that contain maths.
 * Student-side rendering was settled as acceptable, and doing it
 * here rather than from build.py keeps the property this whole directory exists
 * for: neither CI nor an author previewing locally needs Node. */
await build({
  entryPoints: [join(here, "katex-entry.js")],
  outfile: join(outDir, "katex.bundle.js"),
  bundle: true,
  format: "esm",
  minify: true,
  sourcemap: false,
  target: ["es2020"],
  legalComments: "none",
});

/* The whole runtime, rebuilt as one classic script for the standalone export.
 * A page opened from a file cannot load an ES module, so the hosted page's
 * module build is useless there; this is the same source, bundled differently.
 *
 * Committed like the rest of this directory so build.py needs no Node — but
 * unlike the others it depends on assets/tutorial-runtime.js rather than on a
 * pin, so it goes stale when the runtime changes. CI rebuilds it and fails if
 * the committed copy differs, which is what stops that going unnoticed. */
await build({
  entryPoints: [join(here, "..", "assets", "tutorial-runtime.js")],
  outfile: join(outDir, "standalone.bundle.js"),
  bundle: true,
  format: "iife",
  /* A classic script has no import.meta. assets/pyodide-engine.js uses it
   * only to find the Worker and the Python tools beside itself, and a
   * downloaded page needs neither: the runtime tells the engine to stay on
   * this thread and hands it the tools' source (configurePython()). Said
   * here so the build does not warn about it every time; were the line
   * ever reached, `new URL(name, undefined)` would throw rather than guess. */
  define: { "import.meta.url": "undefined" },
  minify: true,
  sourcemap: false,
  target: ["es2020"],
  legalComments: "none",
});

/* Milkdown's Crepe preset, for editing a page where it stands
 * (assets/inpage-edit.js). No stylesheet is imported in milkdown-entry.js:
 * the page's own styles are the editor's. */
await build({
  entryPoints: [join(here, "milkdown-entry.js")],
  outfile: join(outDir, "milkdown.bundle.js"),
  bundle: true,
  format: "esm",
  minify: true,
  sourcemap: false,
  target: ["es2020"],
  legalComments: "none",
});

/* Unmodified, not bundled: it has no imports, and esbuild's minifier is not
 * worth running on a 4 KB script that needs to stay readable enough for
 * `Service-Worker-Allowed`-less debugging. build.py additionally copies this one file to the
 * site root rather than assets/ -- a service worker's scope is the
 * directory it is served from, and assets/ would be too narrow to cover
 * every tutorial the reload needs to reach. */
await cp(
  join(here, "node_modules", "coi-serviceworker", "coi-serviceworker.js"),
  join(outDir, "coi-serviceworker.js")
);

const katex = join(here, "node_modules", "katex", "dist");
await cp(join(katex, "katex.min.css"), join(outDir, "katex.min.css"));

/* woff2 only. Every browser dewlab targets supports it, and carrying the ttf
 * and woff fallbacks as well would quadruple this directory for nothing. */
const fonts = await readdir(join(katex, "fonts"));
for (const file of fonts.filter((f) => f.endsWith(".woff2"))) {
  await cp(join(katex, "fonts", file), join(outDir, "fonts", file));
}

/* Two accessible reading fonts: Lexend
 * (Google Fonts, designed to reduce the visual complexity linked to
 * reading difficulty) and OpenDyslexic, both SIL OFL 1.1. Self-hosted
 * from the @fontsource packages — matching every other vendored asset
 * here rather than a Google Fonts CDN `<link>`, which this repository's
 * own offline bundle (write_notebook_bundle())
 * could never reach anyway. Regular and bold, roman and italic — four
 * faces per font, the minimum for a page's own bold/italic markdown to
 * render as a real face rather than a synthetic one — except Lexend,
 * which @fontsource ships with no italic face at all (upstream doesn't
 * draw one); its two faces fall back to the browser's own synthetic
 * slant for italic text, same as any other font missing that face.
 *
 * @fontsource ships one CSS file and one woff2 per face; concatenated
 * into a single accessible-fonts.css here rather than linked separately,
 * so a page adds one stylesheet regardless of how many of these faces it
 * ends up using.
 *
 * The woff2 files land directly in fonts/, flat, beside KaTeX's own —
 * not fonts/accessible/ — so build.py's standalone_html() can find them
 * with the exact same FONT_URL_RE it already uses to inline KaTeX's own
 * fonts into a downloaded single-file tutorial page, rather than needing
 * a second copy of that regex and inlining step. Collision with a KaTeX
 * file name is not a real risk: the two projects share no naming
 * convention at all. */
const ACCESSIBLE_FONTS = [
  { pkg: "@fontsource/lexend", slug: "lexend", faces: ["latin-400", "latin-700"] },
  { pkg: "@fontsource/opendyslexic", slug: "opendyslexic",
    faces: ["latin-400", "latin-400-italic", "latin-700", "latin-700-italic"] },
];

let accessibleCss = "";
for (const { pkg, slug, faces } of ACCESSIBLE_FONTS) {
  const pkgDir = join(here, "node_modules", pkg);
  for (const face of faces) {
    // The package's own file names are "<slug>-<face>-normal.woff2" for a
    // roman face ("latin-400" -> "...-latin-400-normal.woff2") and
    // "<slug>-<face>.woff2" for an italic one, since "face" already ends
    // "-italic" there — two different suffix rules, not a typo.
    const isItalic = face.endsWith("-italic");
    const srcFile = isItalic ? `${slug}-${face}.woff2` : `${slug}-${face}-normal.woff2`;
    const outFile = `${slug}-${face}.woff2`;
    await cp(join(pkgDir, "files", srcFile), join(outDir, "fonts", outFile));

    const css = await readFile(join(pkgDir, `${face}.css`), "utf8");
    // Only woff2 (every browser dewlab targets supports it, the same call
    // katex's own fonts above already made), and pointed at where this
    // copies the file to rather than the package's own relative path.
    accessibleCss += css
      .replace(/src: url\([^)]+\) format\('woff2'\),\s*url\([^)]*\) format\('woff'\);/,
                `src: url('fonts/${outFile}') format('woff2');`)
      + "\n";
  }
}
await writeFile(join(outDir, "accessible-fonts.css"), accessibleCss);

console.log(`vendor/ rebuilt: codemirror.bundle.js, katex.bundle.js, standalone.bundle.js, ` +
  `milkdown.bundle.js, katex.min.css, coi-serviceworker.js, ${
  fonts.filter((f) => f.endsWith(".woff2")).length} fonts, accessible-fonts.css (${
  ACCESSIBLE_FONTS.reduce((n, f) => n + f.faces.length, 0)} faces)`);
