# blog

https://kwangsungjun.github.io/blog/ — [Quarto](https://quarto.org) 블로그.

## 로컬 환경 (최초 1회)

1. Quarto 설치: https://quarto.org/docs/get-started/
2. Python 패키지: `pip install -r requirements.txt`

## 새 글 쓰기

1. `posts/YYYY-MM-DD-slug/index.qmd` 폴더와 파일을 만든다 (예제: `posts/2026-12-14-gradient-flow/`).
2. 미리보기: `quarto preview` (저장할 때마다 자동 새로고침)
3. 코드가 있는 글은 `quarto render` 로 한 번 실행 → `_freeze/` 가 갱신된다.
4. `_freeze/` 까지 함께 commit & push → GitHub Actions 가 `gh-pages` 브랜치로 배포.

> CI는 코드를 다시 실행하지 않고 `_freeze/` 의 결과를 사용합니다.
> 코드를 고쳤다면 반드시 로컬에서 `quarto render` 후 `_freeze/` 를 커밋하세요.

## 문법 요약

| 무엇 | 쓰는 법 | 참조 |
|---|---|---|
| 수식 | `$$ ... $$ {#eq-name}` | `@eq-name` |
| 정리/보조정리/정의 | `::: {#thm-name}` / `#lem-` / `#def-` … `:::` | `@thm-name` |
| 증명 | `::: {.proof}` … `:::` | |
| 그림 (코드 결과) | 셀 안에 `#| label: fig-name`, `#| fig-cap: "..."` | `@fig-name` |
| 논문 인용 | `references.bib` 에 추가 후 `[@key]` | |
| 인터랙티브 (Python) | Plotly 등에서 `fig.show()` | |
| 인터랙티브 (브라우저) | ```` ```{ojs} ```` 셀 (슬라이더 등) | |

`:::` 블록 앞뒤에는 빈 줄을 두세요.

## 참고

- `scripts/strip_plotly_mathjax.py`: Plotly가 자체 MathJax를 끼워 넣어 페이지 수식이 깨지는 문제를 렌더 후 자동으로 고칩니다.
