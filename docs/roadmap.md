# Roadmap RPG Dragon Ball con Agustín y Marcel

Juego privado para la familia: un RPG por turnos que sigue la historia de Goku. Web instalable (PWA) en el teléfono, hecha con Claude Code.

## Etapa 1: Base técnica

- Proyecto PWA en HTML y JavaScript, instalable con "añadir a pantalla de inicio".
- Publicación en Netlify (cuenta existente).
- Login simple con dos perfiles: Agustín y Marcel. Acceso privado.
- Progreso de cada uno guardado en Neon (nivel, experiencia, capítulo, aliados).

## Etapa 2: Motor de batalla (primera beta jugable)

- Combate por turnos: Goku solo contra un dinosaurio.
- Vida, energía (ki), ataque básico, Kamehameha.
- Experiencia y subida de nivel.

## Etapa 3: Historia del primer arco

- Pantallas de diálogo y mapa simple.
- Goku solo, encuentro con Bulma, entrenamiento con el maestro Roshi, llegada de Krillin.
- Combates en equipo.

## Etapa 4: Taller creativo con los niños

- Ellos eligen o dibujan personajes, fondos y enemigos (dibujos escaneados con el teléfono).
- Deciden sonidos y animaciones de ataques.
- Prueban la beta y proponen mejoras.

## Etapa 5: Expansión por sagas

- Nuevos arcos: Raditz, Vegeta, Freezer y más.
- Equipo de hasta cuatro guerreros (Goku, Krillin, Vegeta cuando se une...).
- Transformaciones y nuevas técnicas.

## Para la primera sesión en el computador

- Crear el proyecto con Claude Code y conectar Netlify y Neon.
- Objetivo: tener la Etapa 2 jugable en el teléfono el mismo día.

## La historia por sagas (resumen de memoria, aproximado)

| Saga | Qué pasa | Aliados que se suman | Enemigos y jefes |
| --- | --- | --- | --- |
| 1. Goku y Bulma (Dragon Ball) | Goku niño vive solo en la montaña con su cola y su bastón mágico. Bulma llega buscando las Esferas del Dragón y lo convence de acompañarla. | Bulma, Oolong, Yamcha y Puar | Dinosaurios, lobos, Pilaf y sus secuaces Mai y Shu |
| 2. Entrenamiento con el Maestro Roshi | Goku entrena en Kame House con Krillin: leche a domicilio, arar campos, la caparazón de tortuga. Aprende el Kamehameha. | Maestro Roshi, Krillin | Rivales del Torneo de Artes Marciales (Jackie Chun, Giran, Nam) |
| 3. Ejército de la Patrulla Roja | Goku busca las esferas y se enfrenta a todo un ejército. Sube a la Torre de Karin. | Upa, Bora, Karin, Androide 8 | Coronel Silver, General Blue, Tao Pai Pai, Comandante Red |
| 4. Piccolo Daimaō | El demonio Piccolo mata a Krillin. Goku entrena con Kami y lo derrota. | Ten Shin Han, Chaoz, Yajirobe, Kami | Tambourine, Piccolo Daimaō, Piccolo Jr. |
| 5. Llegada de los Saiyajin (Dragon Ball Z) | Goku adulto descubre que es Saiyajin. Muere y entrena con Kaiō Sama: aprende el Kaioken y la Genkidama. | Gohan, Piccolo (ahora aliado) | Raditz, Saibaimen, Nappa, Vegeta |
| 6. Planeta Namek | Viaje a Namek por otras esferas. Goku se transforma en Super Saiyajin. | Vegeta (aliado a medias), Dende | Fuerzas Especiales Ginyu, Zarbon, Dodoria, Freezer |
| 7. Androides y Cell | Androides creados por el Dr. Gero amenazan la Tierra. Gohan supera a todos. | Trunks del futuro, Androide 16 | Androides 19 y 20, 17 y 18, Cell |
| 8. Majin Buu | Un ser mágico casi indestructible. Fusión y Super Saiyajin 3. Vegeta se vuelve bueno de verdad. | Goten, Trunks niño, Gotenks, Vegetto, Mr. Satán | Babidi, Dabra, Majin Buu (gordo, malvado, Kid Buu) |

Personajes jugables posibles: Goku siempre, y en el equipo de hasta cuatro guerreros Krillin, Yamcha, Ten Shin Han, Piccolo, Gohan y Vegeta.

## Sistema de juego (propuesta)

Combate por turnos con términos de la serie: la vida y el ki (energía vital) son los dos recursos clave.

| Término de la serie | Función en el juego |
| --- | --- |
| Vida | Puntos de salud; a cero, el guerrero cae |
| Ki (energía vital) | El maná: lo gastan las técnicas especiales |
| Cargar ki | Acción del turno que recupera ki a cambio de no atacar |
| Nivel de pelea | Nivel del personaje; sube con la experiencia de cada batalla |
| Semilla del ermitaño (Senzu) | Objeto raro que recupera toda la vida y el ki |
| Esferas del Dragón | Coleccionables de cada saga; reunir las siete da un deseo (premio especial) |
| Transformaciones | Kaioken, Super Saiyajin: más fuerza, pero gastan ki cada turno |

Técnicas de Goku según avanza la historia:

1. Golpe y patada: sin coste de ki.
2. Bastón mágico: ataque a distancia en la primera saga.
3. Kamehameha: gran daño, coste alto de ki.
4. Kaioken: multiplica la fuerza unos turnos, cuesta ki y algo de vida.
5. Genkidama: el ataque definitivo, se carga varios turnos con ayuda del equipo.
6. Super Saiyajin: transformación a partir de la saga de Namek.

Cada aliado tiene su técnica propia: Krillin el Kienzan, Piccolo el Makankosappo, Vegeta el Galick Ho, Ten Shin Han el Taiyoken (ciega al enemigo un turno).

Progresión: cada batalla da experiencia; al subir de nivel aumentan vida, ki y fuerza, y en momentos clave de la historia se desbloquea una técnica nueva. El entrenamiento con un maestro puede ser un minijuego que da bonificaciones.

## Historia detallada, parte 1: Dragon Ball (Goku niño)

Según Wikipedia, la serie original tiene 153 episodios en 7 sagas: Pilaf (13), 21.º Torneo (15), Patrulla Roja (40), Palacio de Uranai Baba, 22.º Torneo, Piccolo Daimaō y 23.º Torneo. El resto del detalle es de memoria, aproximado.

### Capítulo 1: La montaña Paoz

- Historia: Goku vive solo y entrena con el bastón mágico. Bulma lo atropella con su coche, buscando las Esferas del Dragón; él tiene la de cuatro estrellas, recuerdo de su abuelo Gohan.
- Mapa: bosque y río, cabaña del abuelo. Tutorial de combate.
- Enemigos: peces gigantes, lobos, un pterodáctilo. Bulma se une como soporte.

### Capítulo 2: Aldea Aru y el desierto

- Historia: Oolong, que cambia de forma, tiene secuestradas a las chicas de la aldea. Luego, en el desierto, aparecen Yamcha y Puar.
- Mapa: aldea, desierto con dunas, cueva de Yamcha.
- Jefes: Oolong (cambia de forma cada turno), Yamcha (Rōga Fūfūken).

### Capítulo 3: La montaña Fry-pan

- Historia: el castillo del Rey Gyūmaō arde. Goku conoce a Chi-Chi y va a Kame House a buscar el abanico de Roshi; Roshi apaga el fuego con el primer Kamehameha y Goku lo copia.
- Mapa: montaña en llamas, isla de Kame House.
- Minijuego: llevar agua o esquivar llamas.

### Capítulo 4: El castillo de Pilaf

- Historia: Pilaf, Mai y Shu reúnen las esferas. Oolong pide su deseo antes: unos calzoncillos. Goku ve la luna llena y se transforma en Ōzaru, el mono gigante.
- Mapa: castillo con trampas y calabozo.
- Jefe: el robot de Pilaf. Evento: transformación en Ōzaru.

### Capítulo 5: Entrenamiento con el Maestro Roshi

- Historia: Goku y Krillin entrenan en Kame House: repartir leche corriendo, arar con las manos, nadar perseguidos por tiburones, con la caparazón de tortuga a la espalda.
- Mapa: isla y pueblo.
- Minijuegos de entrenamiento que suben la fuerza. Krillin se une al equipo.

### Capítulo 6: 21.º Torneo de Artes Marciales (primer "gimnasio")

- Historia: Goku y Krillin compiten. Roshi se disfraza de Jackie Chun para darles una lección.
- Mapa: ciudad Papaya y el ring.
- Combates seguidos: Bacterian, Giran, Nam y Jackie Chun como jefe final.

### Capítulo 7: La Patrulla Roja

- Historia: un ejército busca las esferas. Goku recorre el norte nevado (Torre Músculo, Androide 8), la ciudad pirata bajo el agua (General Blue), Pueblo Pingüino (Arale), la Tierra Sagrada de Karin (Upa y su padre Bora, el asesino Tao Pai Pai), y al final el cuartel general.
- Mapas: uno por zona; es la saga más larga.
- Minijuego: subir la Torre de Karin con secuencias de flechas y conseguir el agua sagrada.
- Jefes: Coronel Silver, General White, General Blue, Tao Pai Pai, Comandante Red.

### Capítulo 8: El Palacio de Uranai Baba

- Historia: la adivina hace pelear a Goku contra sus cinco luchadores; el último es su abuelo Gohan, que vuelve del más allá un día.
- Mapa: palacio con ring.
- Combates seguidos, perfecto como segundo "gimnasio".

### Capítulo 9: 22.º Torneo de Artes Marciales

- Historia: tres años de entrenamiento después. Rivalidad con la escuela de la Grulla: Ten Shin Han y Chaoz, que al final se hacen amigos.
- Jefes: Chaoz, Ten Shin Han (Taiyoken, cuatro brazos).

### Capítulo 10: Piccolo Daimaō

- Historia: un demonio liberado mata a Krillin y quiere conquistar el mundo. Goku sube a la Torre de Karin, bebe el agua ultra divina y vence a Piccolo atravesándolo.
- Mapas: ciudades destruidas, Torre de Karin, Palacio del Rey.
- Jefes: Tambourine, Cymbal, Drum, Piccolo Daimaō. Yajirobe y la primera semilla del ermitaño.

### Capítulo 11: El Templo de Kami y el 23.º Torneo

- Historia: Goku entrena con Kami y Mr. Popo en el templo del cielo. En el torneo pelea contra Piccolo Jr. y se casa con Chi-Chi.
- Mapa: el templo en el cielo, el ring.
- Jefe final de Dragon Ball: Piccolo Jr. Goku ya es adulto: puente hacia Dragon Ball Z.

## Batallas más ricas

### Estilos de combate (fortalezas y debilidades tipo Pokémon)

Cinco estilos en ciclo; cada uno hace daño x1,5 al siguiente y x0,75 al anterior.

| Estilo | Fuerte contra | Débil contra | Ejemplos |
| --- | --- | --- | --- |
| Fuerza (cuerpo a cuerpo) | Técnica | Velocidad | Goku, Nappa, Ōzaru |
| Técnica (artes marciales) | Ki | Fuerza | Roshi, Ten Shin Han, Krillin |
| Ki (ataques de energía) | Magia | Técnica | Vegeta, Freezer, Cell |
| Magia (demonios, hechizos) | Velocidad | Ki | Piccolo, Babidi, Majin Buu |
| Velocidad | Fuerza | Magia | Yamcha, Ginyu, Androide 18 |

La raza (Saiyajin, Namekiano, Humano, Androide) da un rasgo pasivo: el Saiyajin vuelve más fuerte tras quedar casi sin vida; el Namekiano regenera algo de vida; el Androide tiene ki infinito pero no puede cargar.

### Bulma como soporte

- Cápsulas: curan, dan un escudo, sacan una moto para huir o un robot que pelea un turno.
- Radar del Dragón: muestra en el mapa dónde está la próxima esfera.
- Analiza al enemigo: revela su estilo y su debilidad.

### Ataques con habilidad (no solo apretar un botón)

- Kamehameha: mantener pulsado para llenar la barra; soltar en la zona dorada da daño crítico, pasarse la desperdicia.
- Golpes: tocar en el momento justo cuando el círculo se cierra, para encadenar combos.
- Esquivar: deslizar el dedo en la dirección indicada cuando el enemigo ataca.
- Choque de energía: si los dos lanzan rayos a la vez, gana quien toque la pantalla más rápido.

### Minijuegos en la historia

- Torre de Karin: secuencias de flechas cada vez más rápidas; un error y Goku cae al principio.
- Repartir leche con Roshi: carrera esquivando obstáculos.
- Camino de la Serpiente (Dragon Ball Z): correr sin caerse para llegar donde Kaiō Sama.
- Atrapar a Bubbles, el mono de Kaiō Sama: tocarlo cuando aparece.

### Torneos como "gimnasios"

- Cada ciudad tiene su torneo o reto: 21.º, 22.º y 23.º Torneo, Palacio de Uranai Baba, Juegos de Cell.
- Hay que ganar todos los combates seguidos, sin curar entre ellos (o solo un poco).
- Si pierdes, vuelves a la ciudad a entrenar y lo reintentas.
- Premio: una técnica nueva, una medalla y desbloquear el siguiente mapa.
