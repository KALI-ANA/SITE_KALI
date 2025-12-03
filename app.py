from flask import Flask, url_for, render_template_string

app = Flask(__name__)

# HTML da página inicial
INDEX_HTML = (
    "<!doctype html>"
    "<html lang='pt-BR'>"
    "<head>"
    "  <meta charset='utf-8'>"
    "  <meta name='viewport' content='width=device-width,initial-scale=1'>"
    "  <title>mini_site_kali</title>"
    "  <style>"
    "    body{background:#000;color:#fff;font-family:Arial,sans-serif;margin:0}"
    "    header{display:flex;justify-content:space-between;padding:12px 18px}"
    "    .logo{color:#ff2fa6;font-weight:700}"
    "    nav a{color:#fff;text-decoration:none;margin-left:12px}"
    "    nav a:hover{color:#ff2fa6}"
    "    .center{padding:80px 18px;text-align:center}"
    "    .perfil{width:140px;height:140px;border-radius:50%;border:4px solid #ff2fa6;object-fit:cover}"
    "  </style>"
    "</head>"
    "<body>"
    "  <header>"
    "    <div class='logo'>mini_site_kali</div>"
    "    <nav>"
    "      <a href='/'>Início</a>"
    "      <a href='/coisas_preferidas'>Coisas Preferidas</a>"
    "      <a href='/curiosidades'>Curiosidades</a>"
    "    </nav>"
    "  </header>"
    "  <div class='center'>"
    "    <h1>Olá, eu sou a Kali</h1>"
    "    <p>Sou web desenvolvedora</p>"
    "    <img src='{{ url_for(\"static\", filename=\"perfil.jpg\") }}' alt='perfil' class='perfil'>"
    "  </div>"
    "</body>"
    "</html>"
)

# HTML da página 'coisas_preferidas'
COISAS_HTML = (
    "<!doctype html>"
    "<html lang='pt-BR'>"
    "<head>"
    "  <meta charset='utf-8'>"
    "  <meta name='viewport' content='width=device-width,initial-scale=1'>"
    "  <title>Coisas Preferidas - Kali</title>"
    "  <style>"
    "    body{background:#000;color:#fff;font-family:Arial,sans-serif;margin:0}"
    "    header{display:flex;justify-content:space-between;padding:12px 18px}"
    "    .logo{color:#ff2fa6;font-weight:700}"
    "    nav a{color:#fff;text-decoration:none;margin-left:12px}"
    "    nav a:hover{color:#ff2fa6}"
    "    .center{padding:60px 18px;text-align:center}"
    "    .cards{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:16px}"
    "    .card img{width:120px;height:90px;object-fit:cover;border-radius:10px;border:3px solid #ff2fa6}"
    "    ul{max-width:700px;margin:0 auto;line-height:1.8;text-align:left}"
    "  </style>"
    "</head>"
    "<body>"
    "  <header>"
    "    <div class='logo'>mini_site_kali</div>"
    "    <nav>"
    "      <a href='/'>Início</a>"
    "      <a href='/coisas_preferidas'>Coisas Preferidas</a>"
    "      <a href='/curiosidades'>Curiosidades</a>"
    "    </nav>"
    "  </header>"
    "  <div class='center'>"
    "    <h2>Coisas que amo</h2>"
    "    <ul>"
    "      <li>amo sair para comer</li>"
    "      <li>amo ver paisagem bonita como pôr do sol</li>"
    "      <li>jogar vôlei com meus amigos</li>"
    "    </ul>"
    "    <div class='cards'>"
    "      {% for i in range(1,8) %}"
    "        <div class='card'><img src='{{ url_for(\"static\", filename=\"photo\" + str(i) + \".jpg\") }}' alt='photo{{i}}'></div>"
    "      {% endfor %}"
    "    </div>"
    "  </div>"
    "</body>"
    "</html>"
)

# HTML da página 'curiosidades'
CURIOS_HTML = (
    "<!doctype html>"
    "<html lang='pt-BR'>"
    "<head>"
    "  <meta charset='utf-8'>"
    "  <meta name='viewport' content='width=device-width,initial-scale=1'>"
    "  <title>Curiosidades - Kali</title>"
    "  <style>"
    "    body{background:#000;color:#fff;font-family:Arial,sans-serif;margin:0}"
    "    header{display:flex;justify-content:space-between;padding:12px 18px}"
    "    .logo{color:#ff2fa6;font-weight:700}"
    "    nav a{color:#fff;text-decoration:none;margin-left:12px}"
    "    nav a:hover{color:#ff2fa6}"
    "    .center{padding:60px 18px;text-align:center}"
    "    .cards{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:16px}"
    "    .card img{width:120px;height:90px;object-fit:cover;border-radius:10px;border:3px solid #ff2fa6}"
    "    video{max-width:100%;border-radius:8px;border:3px solid #ff2fa6;margin-top:12px}"
    "    ul{max-width:700px;margin:0 auto;line-height:1.8;text-align:left}"
    "  </style>"
    "</head>"
    "<body>"
    "  <header>"
    "    <div class='logo'>mini_site_kali</div>"
    "    <nav>"
    "      <a href='/'>Início</a>"
    "      <a href='/coisas_preferidas'>Coisas Preferidas</a>"
    "      <a href='/curiosidades'>Curiosidades</a>"
    "    </nav>"
    "  </header>"
    "  <div class='center'>"
    "    <h2>Curiosidades</h2>"
    "    <ul>"
    "      <li>Faço academia</li>"
    "      <li>Tenho uma cachorra chamada Cruela</li>"
    "      <li>Dancei quadrilha</li>"
    "      <li>Jogo sinuca</li>"
    "      <li>Trabalho na secretaria da APAE Tefé</li>"
    "      <li>Já me fantasiei no Dia das Crianças</li>"
    "      <li>Amo passear com meu sobrinho</li>"
    "    </ul>"
    "    <div class='cards'>"
    "      {% for i in range(1,11) %}"
    "        <div class='card'><img src='{{ url_for(\"static\", filename=\"curio\" + str(i) + \".jpg\") }}' alt='curio{{i}}'></div>"
    "      {% endfor %}"
    "    </div>"
    "    <div style='margin-top:16px'>"
    "      <h3>Vídeo</h3>"
    "      <video controls src='{{ url_for(\"static\", filename=\"curiosidade_video.mp4\") }}'></video>"
    "    </div>"
    "  </div>"
    "</body>"
    "</html>"
)

@app.route('/')
def index():
    return render_template_string(INDEX_HTML)

@app.route('/coisas_preferidas')
def coisas_preferidas():
    return render_template_string(COISAS_HTML)

@app.route('/curiosidades')
def curiosidades():
    return render_template_string(CURIOS_HTML)

if __name__ == '__main__':
    # roda no host 0.0.0.0 para facilitar testes em containers/VM se precisar
    app.run(debug=True, host='0.0.0.0')
