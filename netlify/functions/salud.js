// GET /api/salud → comprueba que la función llega a Neon. No devuelve datos personales.
import { neon } from '@neondatabase/serverless';

export default async () => {
  try {
    const sql = neon(process.env.DATABASE_URL);
    const [{ n }] = await sql`SELECT count(*)::int AS n FROM perfiles`;
    return Response.json({ ok: true, perfiles: n });
  } catch {
    return Response.json({ ok: false }, { status: 500 });
  }
};

export const config = { path: '/api/salud' };
