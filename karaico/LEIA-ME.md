# Karaicó

Karaokê baseado no Performous, com **velocidade** (sem mudar o tom) e **tom** (sem mudar a
velocidade) ajustáveis **durante a música**. Letra, notas, vídeo e pontuação acompanham.

## Como mudar
- Na tela de cantar: **Ctrl+F5 / Ctrl+F6** velocidade -5 % / +5 % (de 50 % a 150 %);
  **Ctrl+F7 / Ctrl+F8** tom -1 / +1 semitom (de -12 a +12); **Ctrl+F9** volta ao normal.
  A velocidade e o tom aparecem no alto da tela quando não estão no normal.
- Por arquivo (para controle remoto, ex.: um celular): o lançador `karaico` define
  `KARAICO_CONTROLE` (padrão `$XDG_RUNTIME_DIR/karaico-controle`). O Karaicó lê o arquivo
  4 vezes por segundo:
  - 1ª linha: `velocidade tom`, por exemplo `0.85 -2` (85 %, dois semitons abaixo);
  - 2ª linha (opcional): `comando <número> <pausa|continua|voltar|avancar|inicio|foto|menu>`.
    Cada número novo executa uma vez (`voltar`/`avancar` = Ctrl+←/Ctrl+→, `inicio` = Ctrl+Home,
    `foto` = captura de tela). O comando que já estava no arquivo quando o Karaicó abriu é ignorado.
  Grave o arquivo de uma vez (escreva num temporário e renomeie).
- Ao abrir: variáveis `KARAICO_VELOCIDADE` (ex.: `0.8`) e `KARAICO_TOM` (ex.: `-2`).
- `KARAICO_AUTOCANTAR=<parte do nome>` abre direto a música para cantar.
- `tocar <número> <pasta da música>` (linha do arquivo de controle, no lugar do `comando`): vai direto para a
  música (nome da pasta dentro da pasta de músicas, ou caminho completo) e começa a cantar (1 cantor, microfone
  padrão). Se outra música estiver tocando, ela para e a nova começa. Pasta não encontrada: aviso na tela.
  Comando `menu`: para a música e volta à lista. `KARAICO_TOCAR=<pasta>` faz o mesmo ao abrir (espera a lista
  de músicas carregar). Comando gravado depois que o Karaicó abriu vale mesmo na 1ª leitura do arquivo.

## Como funciona
- O áudio da música passa pela Rubber Band Library em modo tempo real (tempo e tom separados).
- O relógio da música anda na velocidade escolhida, então letra, notas, vídeo e pontuação seguem
  o tempo da música sem alterar o arquivo `.txt`.
- Na pontuação, a voz cantada é trazida de volta ao tom original antes de comparar com as notas:
  quem canta no tom novo pontua normalmente.

## Nome na tela
- Janela, logo da tela inicial, textos (todas as línguas) e nomes de temas mostram **Karaicó**:
  título da janela `Karaicó`, classe da janela (WM_CLASS / app_id) `karaico`, a mesma do lançador.
- Os textos traduzidos passam por `karaico::nome` (`game/karaico.hh`), que troca "Performous" por
  "Karaicó" (endereços como performous.org ficam como estão). Os arquivos de tradução e o nome
  interno (`PACKAGE`, pastas de dados `performous`) não mudam, para seguir as atualizações do Performous.
- Logos: `python3 karaico/gerar-logos.py` regrava o `logo.svg` de cada tema.
- `karaico --version` mostra `Karaicó (baseado no Performous <versão>)`; capturas de tela: `~/Karaico_N.png`.

## Instalar (Linux)
Precisa das dependências de compilação do Performous e da `librubberband`. Depois:

    karaico/instalar.sh            # instala em ~/.local/opt/karaico

O executável chama-se `karaico` (não substitui o `performous` do sistema) e usa configuração
própria em `~/.config/karaico` (copiada da do Performous na primeira vez).

Licença e créditos: veja `CREDITOS.md` e `LICENSE.md`.
