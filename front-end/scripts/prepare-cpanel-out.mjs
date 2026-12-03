import { copyFileSync, writeFileSync, existsSync } from "fs";
import { join } from "path";

const outDir = join(process.cwd(), "out");
const esHtml = join(outDir, "es.html");
const indexHtml = join(outDir, "index.html");

if (!existsSync(esHtml)) {
  console.warn("[prepare-cpanel-out] out/es.html missing — skip");
  process.exit(0);
}

copyFileSync(esHtml, indexHtml);

// Path routing on the marketing apex (mirrors Netlify redirects + WWT host pattern):
//   /                 → public site (DirectoryIndex)
//   /admin/login      → portal admin login
//   /customer-login   → client customer login
writeFileSync(
  join(outDir, ".htaccess"),
  [
    "DirectoryIndex index.html es.html",
    "RewriteEngine On",
    "",
    "# Admin portal lives on portal.* — never serve from the marketing docroot",
    "RewriteRule ^admin/login/?$ https://portal.wwt.com.py/admin/login [R=302,L]",
    "RewriteRule ^admin/?$ https://portal.wwt.com.py/admin/login [R=302,L]",
    "RewriteRule ^admin/(.*)$ https://portal.wwt.com.py/admin/$1 [R=302,L]",
    "",
    "# Customer auth lives on client.* — never serve these paths from the marketing site",
    "RewriteRule ^customer-login/?$ https://client.wwt.com.py/customer-login [R=302,L]",
    "RewriteRule ^customer-register/?$ https://client.wwt.com.py/customer-register [R=302,L]",
    "RewriteRule ^customer-mylogin/?$ https://client.wwt.com.py/customer-mylogin [R=302,L]",
    "",
    "# Pretty Spanish paths → static export",
    "RewriteRule ^servicios/?$ /es/servicios.html [L]",
    "RewriteRule ^rastreo/?$ /es/rastreo.html [L]",
    "RewriteRule ^tarifas/?$ /es/tarifas.html [L]",
    "RewriteRule ^sobre-nosotros/?$ /es/sobre-nosotros.html [L]",
    "RewriteRule ^preguntas-frecuentes/?$ /es/preguntas-frecuentes.html [L]",
    "RewriteRule ^contacto/?$ /es/contacto.html [L]",
    "",
  ].join("\n")
);

console.log("[prepare-cpanel-out] Wrote out/index.html and out/.htaccess");
