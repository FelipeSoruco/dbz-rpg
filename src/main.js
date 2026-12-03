// Página provisional: comprueba que el servidor llega a la base de datos.
const el = document.getElementById('salud');
fetch('/api/salud')
  .then((r) => r.json())
  .then((d) => { el.textContent = d.ok ? `Conexión lista ✅ (${d.perfiles} perfiles)` : 'Sin conexión con la base ❌'; })
  .catch(() => { el.textContent = 'Sin internet: se revisará después.'; });
