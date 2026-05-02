# 0/1 Knapsack: DP vs Greedy

Algoritma Analizi dönem projesi — **dinamik programlama** (kesin çözüm) ile **açgözlü (greedy, değer/ağırlık oranı)** yaklaşımının karşılaştırması.

## Çalıştırma

    pip install -r requirements.txt
    python main.py

Çıktı: konsolda süre / değer / yaklaşım oranı; `results/` altında iki grafik (`time_vs_n.png`, `value_comparison.png`).

## Yapı

| Dosya | Açıklama |
|--------|----------|
| `main.py` | Deney ve çizim |
| `data_generator.py` | Rastgele örnekler |
| `knapsack_dp.py` | DP ile optimal değer |
| `knapsack_greedy.py` | Greedy çözüm |
| `paper.tex` | IEEEtran bildiri kaynağı |

## Rapor

LaTeX bildirisi `paper.tex`; derlemek için `IEEEtran.cls` ve `ieee_template/` gerekir. İstersen [Overleaf IEEE şablonu](https://www.overleaf.com/latex/templates/ieee-conference-template/grfzhhncsfqn) kullan. Grafikler `paper.tex` ile uyumlu olmalı.

## Şablon / kaynak

`ieee_template` içeriği CTAN IEEEtran dağıtımından alınmıştır; akademik kullanım için projede tutulmuştur.
