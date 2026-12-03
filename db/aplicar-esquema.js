// Aplica db/schema.sql en la base de DATABASE_URL (variable de entorno; nunca en el código).
import { readFileSync } from 'node:fs';
import { neon } from '@neondatabase/serverless';

const url = process.env.DATABASE_URL;
if (!url) throw new Error('Falta la variable DATABASE_URL');
const sql = neon(url);

const texto = readFileSync(new URL('./schema.sql', import.meta.url), 'utf8')
  .split('\n').filter((l) => !l.trim().startsWith('--')).join('\n');
const sentencias = texto.split(/;\s*$/m).map((s) => s.trim()).filter(Boolean);
for (const s of sentencias) await sql.query(s);

const perfiles = await sql.query('SELECT p.id, p.nombre, p.pin_hash IS NOT NULL AS tiene_pin, g.nivel FROM perfiles p JOIN progreso g ON g.perfil_id = p.id ORDER BY p.id');
console.log(`Esquema aplicado (${sentencias.length} sentencias). Perfiles:`, perfiles);
