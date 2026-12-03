-- Esquema de dbz-rpg. Se puede aplicar varias veces sin romper nada.
-- Cada sentencia termina en ";" al final de la línea (así la separa db/aplicar-esquema.js).

-- Un perfil por niño. El PIN se guarda solo como hash (nunca el número).
CREATE TABLE IF NOT EXISTS perfiles (
  id              text PRIMARY KEY,           -- 'agustin', 'marcel'
  nombre          text NOT NULL,              -- 'Agustín', 'Marcel'
  pin_hash        text,                       -- null = todavía no creó su PIN
  pin_salt        text,
  intentos        integer NOT NULL DEFAULT 0, -- PIN equivocados seguidos
  bloqueado_hasta timestamptz,                -- pausa corta tras varios errores
  creado          timestamptz NOT NULL DEFAULT now()
);

-- Progreso de cada perfil.
CREATE TABLE IF NOT EXISTS progreso (
  perfil_id   text PRIMARY KEY REFERENCES perfiles(id),
  nivel       integer NOT NULL DEFAULT 1,
  experiencia integer NOT NULL DEFAULT 0,
  capitulo    text    NOT NULL DEFAULT 'paoz',
  aliados     jsonb   NOT NULL DEFAULT '[]',
  datos       jsonb   NOT NULL DEFAULT '{}',  -- lo que se sume después (técnicas, esferas...)
  version     integer NOT NULL DEFAULT 0,     -- sube con cada guardado (para sincronizar sin conexión)
  actualizado timestamptz NOT NULL DEFAULT now()
);

INSERT INTO perfiles (id, nombre) VALUES ('agustin', 'Agustín'), ('marcel', 'Marcel') ON CONFLICT (id) DO NOTHING;
INSERT INTO progreso (perfil_id) VALUES ('agustin'), ('marcel') ON CONFLICT (perfil_id) DO NOTHING;
