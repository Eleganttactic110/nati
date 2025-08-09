import os
import webbrowser

archivo_html = "index.html"

html = """
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>🌹Feliz Cumpleaños Nati🌹</title>
  <style>
    body {
      margin: 0;
      font-family: Arial, sans-serif;
      text-align: center;
      position: relative;
    }
    body::before {
      content: "";
      position: fixed;
      top: 0; left: 0; right: 0; bottom: 0;
      background: url('https://i.makeagif.com/media/2-14-2021/MAfEOC.gif') center center fixed;
      background-size: cover;
      opacity: 0.35;
      z-index: -1;
    }
    .corner {
      position: fixed;
      width: 100px;
      height: 100px;
      z-index: 10;
    }
    .top-left { top: 10px; left: 10px; }
    .top-right { top: 10px; right: 10px; }
    .bottom-left { bottom: 10px; left: 10px; }
    .bottom-right { bottom: 10px; right: 10px; }

    .back-button {
      position: fixed;
      top: 15px;
      left: 110px;
      background-color: #ff6699;
      color: white;
      padding: 8px 14px;
      border: none;
      border-radius: 6px;
      cursor: pointer;
      font-weight: bold;
      z-index: 9;
    }

    h1 {
      margin-top: 80px;
      color: #cc3366;
      font-size: 2.5em;
      text-shadow: 1px 1px 2px #fff;
    }

    .phrase {
      font-size: 1.2em;
      color: #000;
      background-color: transparent;
      display: inline;
      padding: 0;
      border-radius: 0;
    }

    .envelope {
      width: 150px;
      margin-top: 25px;
      cursor: pointer;
    }

    .menu {
      display: none;
      margin-top: 30px;
    }

    .menu-item {
      display: inline-block;
      margin: 10px 30px;
      text-align: center;
    }

    .menu-item img {
      width: 120px;
      cursor: pointer;
    }

    .menu-item span {
      display: block;
      margin-top: 8px;
      font-weight: bold;
      color: #cc3366;
    }

    .section {
      display: none;
      position: relative;
      margin: 40px auto;
      padding: 20px;
      background: rgba(255,255,255,0.9);
      border-radius: 10px;
      max-width: 600px;
      color: #000;
      box-shadow: 0 0 10px rgba(0,0,0,0.1);
      z-index: 1;
    }

    .side-img {
      position: absolute;
      width: 160px;
      top: 50%;
      transform: translateY(-50%);
      z-index: 0;
    }

    .section#video .side-img.left,
    .section#carta .side-img.left,
    .section#acrostico .side-img.left { left: -180px; }

    .section#video .side-img.right,
    .section#carta .side-img.right,
    .section#acrostico .side-img.right { right: -180px; }

    @media (max-width: 600px) {
      .side-img { display: none; }
    }

    video {
      width: 100%;
      border-radius: 10px;
    }
  </style>
</head>
<body>
  <button class="back-button" onclick="goBack()">Regresar</button>

  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner top-right" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-left" /></a>
  <a href="https://www.google.com"><img src="https://www.gifsanimados.org/data/media/527/corazon-con-cara-imagen-animada-0079.gif" class="corner bottom-right" /></a>

  <h1>🌹Querida Nati, Feliz Cumpleaños Atrasado y Feliz Vida🌹</h1>
  <p><strong>❤Gracias por ser una mujer maravillosa que ilumina la vida de todos los que te conocemos, sigue adelante luchando por tus sueños y nunca olvides que hay personas que te queremos y apoyamos siempre, nunca olvides lo valiosa y talentosa que eres y que nunca estas sola, ahi estaré siempre que me necesites❤</div>
  <br />
  <p><strong>🌹Porfavor da clic en la "ROSA" para empezar🌹</strong></p>
  <br />
  <img src="https://i.pinimg.com/originals/a0/5a/cf/a05acf4dc41f3d94dea2703003c29359.gif" class="envelope" onclick="document.getElementById('menu').style.display='block'" />
  
  <p>🌹Ninguna flor se compara con tu belleza que tienes tanto en tu interior como en el exterior, porque ser una buena persona es lo mas importante asi como tu eres, llena de valores y principios, nadie se compara contigo como tu no hay dos y eso te hace aun mas valiosa🌹</p>
  <div id="menu" class="menu">
    <p><strong>Porfavor da clic en cada imagen para abrir tu sorpresa 🎁, el contenido se vera debajo de cada imagen</strong></p>
    <p>💌1.El primero es una carta la cual te pido la leas detenidamente y te pido porfavor me digas que piensas de ella 💌</p>
    <p>🎶2.Es el video de una canción la cual te la dedico🎶</p>
    <p>🌹3.Es una sopresa o bueno un poema corto de mi autoria que espero te guste🌹</p>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/ca/7c/7a/ca7c7a089784e8f02ca4d81d9ae008ab.gif" onclick="show('carta')" />
      <span>Carta</span>
    </div>
    <div class="menu-item">
      <img src="https://media4.giphy.com/media/v1.Y2lkPTZjMDliOTUycncwaXFtYWIxa3MybnA1N3JzYTVweWR6d2JuMWp0bG91M2RrazFuayZlcD12MV9naWZzX3NlYXJjaCZjdD1n/mcsPU3SkKrYDdW3aAU/source.gif" onclick="show('video')" />
      <span>Video</span>
    </div>
    <div class="menu-item">
      <img src="https://i.pinimg.com/originals/21/ff/f6/21fff6cddb4f2fe9744b3b4fecd1f141.gif" onclick="show('acrostico')" />
      <span>Sorpresa</span>
    </div>
  </div>

  <div id="carta" class="section">
    <img src="mi_imagen.jpg" class="side-img left">
    <img src="mi_imagen1.jpg" class="side-img right">
    <h2>💌 Carta para Nati 💌</h2>
    <p>Querida Nati,<br />Te escribo esta carta porque es la unica forma que encontre de poder expresarte algunas cosas que he querido decirte, la verdad es que eres una mujer maravillosa, hermosa yllena de cualidades, te mereces ser feliz y 
    te deseo siempr elo mejor en tu vida y en todos tus proyectos personales, academicos y laborales, siendo honesto debo decir que fue bonito haber podido compartir momentos inolvidables contigo, enserio gracias por haberme dado tu tiempo y 
    alegria en estas semanas, para ser honesto tambien queria pedirte perdon si en algun momento te moleste o incomode tratando de ganarme tu cariño, enserio nunca fue esa la intención, también me disculpo por capaz no ser paciente, 
    es complicado la verdad, pero sobre todo quiero que no dudes que te quiero mucho y que eres maravillosa, enserio que la persona que logre ganarse tu amor pues es muy afortunada. Esta carta tiene doble objetivo, principalmente felicitarte y decirte lo valiosa que eres y que
    deseo que sigas cumpliendo muchos años mas, y nunca olvides lo valiosa que eres, adicionalmente también es para de cierta forma agradecerte por todo y despedirme, no es justo que te siga molestando la verdad con tantas cosas, solo se que mereces ser feliz y 
    me encantaria hacerte feliz, pero lo unico que logro es molestarte y ser impaciente, reconozco mis errores y te pido perdón porque de verdad te amo, me enamore de ti desde la primera vez que te escribi, con la esperanza de ganarme tu amor, a
    la final nunca quise perderte pero yo mismo me encargue de perderte por tantas moelestias, solo queria que sepas eso no se cual sea tu opinion, solo quiero decirte que lo siento, te amo y gracias por todo, de todo corazón disculpae por haberte 
    molestado estas semanas se que no es justo para ti tenerme que aguantar enserio perdon Nati.</p>
    <br />Att: Anthony.R</p>
  </div>

  <div id="video" class="section">
    <img src="mi_imagen2.jpg" class="side-img left">
    <img src="mi_imagen3.jpg" class="side-img right">
    <h2>🎶Canción🎶</h2>
    <video controls>
      <source src="mi_video.mp4" type="video/mp4" />
      Tu navegador no admite la reproducción de video.
    </video>
    <p><br /> 🌹🎶Esta canción que capaz la has escuchado te la dedico por que siento que por fin encontre una chica por la que valio la pena esperar estos años y por quien vale la pena luchar
    para mi eres la mas hermosa y unica por tus cualidades y virtudes que te hacen la mejor mujer y doctora. Te la dedico por que me gustas mucho y porque por fin encontre a la mujer
    que me ha cautivado con su belleza y su personalidad amable y honesta, dado el caso que la canción no sea de tu agrado te pido sobre todo le pongas mas atencion a la letra mas que al ritmo ya que ese es el mensjae que quier transmitir, espero te guste, disculpa por tomar tus fotos, pero debias estar presente en esta sopresa.🌹🎶</p>
  </div>

  <div id="acrostico" class="section">
    <img src="mi_imagen4.jpg" class="side-img left">
    <img src="mi_imagen5.jpg" class="side-img right">
    <h2> Acróstico - 🌹 Nataly 🌹</h2>
    <p style="text-align: left;">
      <strong>💌N</strong> - Noble alma que inspira ternura y confianza 💌<br />
      <strong>💌A</strong> - Alegre presencia que transforma cualquier día 💌<br />
      <strong>💌T</strong> - Transparente como el cielo, sincera y decidida 💌<br />
      <strong>💌A</strong> - Amorosa en tus gestos, siempre tan querida 💌<br />
      <strong>💌L</strong> - Leal a tus sueños, firme en tu andar 💌<br />
      <strong>💌Y</strong> - Y única como tú, imposible de igualar 💌
    </p>
      <p>🌹Te deseo lo mejor en este nuevo año de vida que cumples que sea lleno de bendiciones y exitos para ti y tu familia, te quiero mucho y espero te haya gustado este detalle🌹</p>
    </p>
  </div>

  <script>
    function show(id) {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById(id).style.display = 'block';
    }
    function goBack() {
      document.querySelectorAll('.section').forEach(el => el.style.display = 'none');
      document.getElementById('menu').style.display = 'none';
    }
  </script>
</body>
</html>
"""

with open(archivo_html, "w", encoding="utf-8") as f:
    f.write(html)

webbrowser.open("file://" + os.path.abspath(archivo_html))

print("✅ Página completamente actualizada con video local, acróstico alineado, títulos del menú y estilo refinado.")
