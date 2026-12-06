#pragma once
// Karaicó: velocidade (tempo, sem mudar o tom) e tom (semitons, sem mudar a
// velocidade) NA HORA, com a pontuação acompanhando. Derivado do Performous (GPL v3+).
#include <atomic>
#include <utility>
#include <cmath>
#include <cstdlib>
#include <cstdio>
#include <string>

namespace karaico {
	/// Nome mostrado ao usuário (janela, logo, textos). Os créditos ao Performous ficam em
	/// karaico/CREDITOS.md e no --version ("baseado no Performous").
	constexpr char const* NOME = "Karaicó";
	/// Troca "Performous" por "Karaicó" num texto que vai para a tela (traduções, nomes de temas).
	/// "performous" minúsculo só quando não é endereço (performous.org, github.com/performous).
	inline std::string nome(std::string s) {
		for (auto [de, para] : { std::pair<char const*, char const*>{ "Performous", "Karaicó" }, { "performous", "karaicó" } }) {
			std::string const d(de), p(para);
			for (std::size_t i = s.find(d); i != std::string::npos; i = s.find(d, i)) {
				char const depois = i + d.size() < s.size() ? s[i + d.size()] : ' ';
				if (d[0] == 'p' && (depois == '.' || depois == '/' || (i > 0 && s[i - 1] == '/'))) { i += d.size(); continue; }
				s.replace(i, d.size(), p);
				i += p.size();
			}
		}
		return s;
	}
	/// Velocidade da música (1.0 = normal). Faixa 0.5 a 1.5.
	inline std::atomic<double>& velocidade() {
		static std::atomic<double> v{ [] { const char* e = std::getenv("KARAICO_VELOCIDADE"); double x = e ? std::atof(e) : 1.0; return (x >= 0.5 && x <= 1.5) ? x : 1.0; }() };
		return v;
	}
	/// Tom em semitons (0 = original). Faixa -12 a +12.
	inline std::atomic<int>& tom() {
		static std::atomic<int> t{ [] { const char* e = std::getenv("KARAICO_TOM"); int x = e ? std::atoi(e) : 0; return (x >= -12 && x <= 12) ? x : 0; }() };
		return t;
	}
	/// Testes automáticos: escreve uma linha (sem buffer) no arquivo KARAICO_MARCA, se definido
	inline void marca(char const* texto) {
		if (char const* arq = std::getenv("KARAICO_MARCA")) {
			if (std::FILE* f = std::fopen(arq, "a")) { std::fputs(texto, f); std::fputc('\n', f); std::fclose(f); }
		}
	}
	inline double fatorTom() { return std::pow(2.0, tom().load() / 12.0); }
	/// Ativo (processa o áudio pelo rubberband) se a variável KARAICO=1 ou se velocidade/tom mudaram.
	inline bool ativo() {
		static const bool forcado = std::getenv("KARAICO") != nullptr;
		return forcado || velocidade().load() != 1.0 || tom().load() != 0;
	}
}
