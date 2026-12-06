#!/bin/bash
# Karaicó: compila e instala num prefixo próprio (padrão ~/.local/opt/karaico),
# sem substituir nem alterar o Performous instalado no sistema.
#   uso: karaico/instalar.sh [prefixo]
# Dependências: as mesmas do Performous + librubberband (pacote rubberband).
set -euo pipefail
FONTE=$(cd "$(dirname "$0")/.." && pwd)
PREFIXO=${1:-$HOME/.local/opt/karaico}
BUILD=${KARAICO_BUILD:-$FONTE/build-karaico}

cmake -S "$FONTE" -B "$BUILD" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX="$PREFIXO" \
  -DSELF_BUILT_AUBIO=NEVER -DENABLE_WEBSERVER=OFF -DENABLE_WEBCAM=OFF
cmake --build "$BUILD" -j"$(nproc)"
cmake --install "$BUILD"
# o executável instalado chama-se karaico (o nome performous fica só para o do sistema)
mv -f "$PREFIXO/bin/performous" "$PREFIXO/bin/karaico"
rm -f "$PREFIXO/share/applications/performous.desktop" "$PREFIXO/share/icons/hicolor/scalable/apps/performous.svg"

# créditos e licença
DOC="$PREFIXO/share/doc/karaico"
mkdir -p "$DOC"
cp "$FONTE/LICENSE.md" "$DOC/LICENSE.md"
cp "$FONTE/karaico/CREDITOS.md" "$DOC/CREDITOS.md"
cp "$FONTE/karaico/LEIA-ME.md" "$DOC/LEIA-ME.md"

# ícone
install -Dm644 "$FONTE/karaico/karaico.svg" "$PREFIXO/share/icons/hicolor/scalable/apps/karaico.svg"
install -Dm644 "$FONTE/karaico/karaico.svg" "$HOME/.local/share/icons/hicolor/scalable/apps/karaico.svg"

# lançador: configuração própria (~/.config/karaico), copiada do Performous na 1ª vez,
# para o Karaicó não regravar a configuração do Performous do sistema
mkdir -p "$HOME/.local/bin"
cat > "$HOME/.local/bin/karaico" <<LANCADOR
#!/bin/bash
# Karaicó (instalado por karaico/instalar.sh). Configuração, pontuações e cache próprios,
# para não misturar com o Performous do sistema (versões diferentes gravam formatos diferentes).
ORIG="\${XDG_CONFIG_HOME:-\$HOME/.config}/performous/config.xml"
export XDG_CONFIG_HOME="\$HOME/.config/karaico"
export XDG_DATA_HOME="\$HOME/.local/share/karaico"
mkdir -p "\$XDG_CONFIG_HOME/performous" "\$XDG_DATA_HOME/performous"
# 1ª vez: copia a configuração do Performous (pastas de músicas, microfone, tela)
[ -e "\$XDG_CONFIG_HOME/performous/config.xml" ] || { [ -e "\$ORIG" ] && cp "\$ORIG" "\$XDG_CONFIG_HOME/performous/config.xml"; }
# música nova ou mudada: se alguma pasta de música é mais nova que o cache, apaga o cache
cache="\$XDG_DATA_HOME/performous/songs.json"
if [ -f "\$cache" ]; then
  for d in \$(grep -o '<stringvalue>[^<]*songs[^<]*</stringvalue>' "\$XDG_CONFIG_HOME/performous/config.xml" 2>/dev/null | sed 's/<[^>]*>//g; s|^~|'"\$HOME"'|'); do
    [ -n "\$(find "\$d" -newer "\$cache" -print -quit 2>/dev/null)" ] && { rm -f "\$cache"; break; }
  done
fi
# arquivo de controle: 1ª linha "velocidade tom" (ex.: "0.85 -2"); 2ª linha opcional
# "comando <número> <pausa|continua|voltar|avancar|inicio|foto|menu>" ou "tocar <número> <pasta da música>"
export KARAICO_CONTROLE="\${KARAICO_CONTROLE:-\${XDG_RUNTIME_DIR:-/tmp}/karaico-controle}"
export SDL_VIDEODRIVER="\${SDL_VIDEODRIVER:-x11}"
exec "$PREFIXO/bin/karaico" "\$@"
LANCADOR
chmod +x "$HOME/.local/bin/karaico"

mkdir -p "$HOME/.local/share/applications"
sed -e "s|@BIN@|$HOME/.local/bin/karaico|" -e "s|@ICONE@|karaico|" "$FONTE/karaico/karaico.desktop.in" \
  > "$HOME/.local/share/applications/karaico.desktop"
update-desktop-database "$HOME/.local/share/applications" 2>/dev/null || true
echo "Karaicó instalado em $PREFIXO (abrir: karaico, ou pelo menu de aplicativos)"
