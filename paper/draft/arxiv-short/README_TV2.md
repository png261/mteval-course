# Phần của TV2 (A. Quang Anh) trong bài arXiv

Phần này gồm các cách đo vi sai (MC và biến thể, C\_pair, C\_sub, C\_diff\_entropy), họ khoảng cách thực thi (Cao et al., ED\_*), các meta-metric decision / diagnostic / dispersion, và kết quả RQ1--RQ3 của TV2 trên 11 gói. Xem trước riêng: `tectonic -X compile tv2-preview.tex` (hoặc `pdflatex` + `bibtex`). Bản đầy đủ khoảng 2,4 trang IEEEtran hai cột kể cả 3 bảng và 1 hình; bản rút gọn ~0,3 trang.

## Các file (mỗi file một người phụ trách: TV2)
| File | Chèn vào | Ghi chú |
|:---|:---|:---|
| `sections/04-framework/4-tv2-measures.tex` | `04-framework.tex` | Định nghĩa các cách đo; có `\TODO` chưa đối chiếu Cao 2013 |
| `sections/04-framework/5-tv2-inference.tex` | `04-framework.tex` | Giao thức, $\Delta\tau$ + CI + Holm, hồi quy, Mantel--Haenszel |
| `sections/05-evaluation/4-tv2-delta.tex` | `05-evaluation.tex` | Kết quả RQ1 so với cov\_line; kèm `tables/table5-tv2-delta.tex`, `figures/fig4-tv2-forest.tex` |
| `sections/05-evaluation/5-tv2-mechanism.tex` | `05-evaluation.tex` | RQ2 (thiết kế, tầng quy mô) và RQ3 (OR); kèm `tables/table6-tv2-mh.tex` |
| `sections/05-evaluation/6-tv2-summary.tex` | `05-evaluation.tex` | **Thay** cho hai file trên khi bài chỉ có 4 trang |
| `sections/06-discussion/3-tv2-meta-audit.tex` | `06-discussion.tex` | Kiểm tra meta-metric; kèm `tables/table7-tv2-meta.tex` |
| `sections/06-discussion/4-tv2-threats.tex` | `06-discussion.tex` | Có thể gộp vào `2-threats.tex` |

Thêm một lần `\input{tables/tv2-numbers}` (sau `\begin{document}` hoặc trong phần tiền đề của `main.tex`). Tham chiếu chéo cần có: `sec:sampling` (Nhóm 2). Thư viện: không cần gói mới (dùng `amsmath`, `booktabs`, `graphicx` đã có trong `main.tex`). Nhãn mới: `sec:tv2-*`, `tab:tv2-*`, `fig:tv2-forest`, `eq:mc`. Trích dẫn mới (cuối `references.bib`): `dersimonian1986meta`, `inthout2014hksj`, `mantel1959statistical` (có `TODO` kiểm tra trang/DOI).

## Số liệu
Mọi con số trong văn bản là macro `\tv...` trong `tables/tv2-numbers.tex`; ba bảng và hình sinh bằng
```
cd code && python experiments/make_tv2_paper_assets.py --inp experiments/outputs/tv2_eval_v5 --paper ../paper/draft/arxiv-short
```
từ kết quả của `run_tv2_meta_eval.py`, `analyze_tv2_meta_eval.py`, `analyze_tv2_rq1_rq2.py`, `analyze_tv2_rq3_mh.py`. Không sửa tay các file sinh tự động; chạy lại script khi có dữ liệu mới.

## Cần lưu ý khi ghép
- Hàng SQLite của `tables/table2-subjects.tex` (Nhóm 1) còn ghi 2.000 mutant và 88 bị kill, trong khi gói Zenodo hiện hành có 19.328 mutant (6.112 mutant được chạy tới). Phần TV2 dùng gói mới.
- Phần TV2 dùng 11 gói (không CVC4, vì không mutant nào bị kill).
- `\TODO` trong `4-tv2-measures.tex`: chưa đọc bản đầy đủ của Cao et al. (QSIC 2013).
