# Fase 5 — La skill de Alexa

## Crear la skill

1. Entra a `developer.amazon.com/alexa/console/ask` **con el mismo correo de
   tu cuenta de Amazon**. Si usas otro, la skill no aparece en el Echo.
2. **Create Skill**
3. Nombre: `Claudini`
4. Idioma principal: **Spanish (MX)**. El Echo tiene que estar en el mismo
   idioma.
5. Tipo: **Other** → **Custom**
6. Hospedaje: **Provision your own**
7. Plantilla: **Start from Scratch**
8. En **Invocation**, nombre de invocación: `claudini`

## Modelo de interacción

En **Interaction Model → JSON Editor**, pega el contenido de
`alexa/interaction-model.json`. Luego **Save Model** y **Build Model**.

El slot `AMAZON.SearchQuery` no puede ser la frase completa: Amazon exige una
palabra antes. Por eso todas las frases de ejemplo empiezan con un verbo.

## Endpoint

En **Endpoint**:

- Tipo: **HTTPS**
- Default Region: `https://claudini.tudominio.com/alexa`
- Certificado: *"My development endpoint is a sub-domain of a domain that has a
  wildcard certificate from a certificate authority"*

Copia el **Skill ID** que aparece ahí y ponlo en `server/.env`. Guarda y vuelve
a dar **Build Model**.

## Probar

Primero en el simulador: pestaña **Test**, switch en **Development**, escribe
`abre claudini`.

Luego en el aparato:

```
Tú:    Alexa, abre Claudini
Alexa: Listo, dime qué necesitas.
Tú:    Pregunta cuál es la capital de Mongolia
Alexa: Ulán Bator.
Tú:    Pon música de los Beatles
Alexa: Reproduciendo música de los Beatles.
```

## Cómo funciona la conversación

La skill deja la sesión abierta después de cada respuesta
(`shouldEndSession: false`), así que puedes seguir preguntando sin repetir la
invocación. Si te quedas callado unos segundos, el micrófono se cierra y
regresa Alexa normal. Para salir a propósito: "salir" o "para".

## Comprobación de la fase

Que el Echo conteste con Claude a una pregunta y ejecute una acción en el
servidor. Revisa `journalctl -u claudini -f` mientras lo pruebas.
