# blog

https://kwangsungjun.github.io/blog/ — [Quarto](https://quarto.org) 블로그.

## 로컬 환경 (최초 1회)

1. Quarto 설치: https://quarto.org/docs/get-started/
2. Python 패키지: `pip install -r requirements.txt`
3. 커널 훅 설치: `python scripts/install_kernel_hook.py`
   (Plotly가 자체 MathJax를 넣어 수식이 깨지는 것을 막습니다. 아래 참고)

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

## Plotly와 수식

Plotly의 노트북 렌더러는 그림마다 자체 MathJax 3을 끼워 넣습니다. 이것이 Quarto의 MathJax를 덮어써서 페이지의 모든 수식이 깨집니다.

- `scripts/kernel_startup.py`: Quarto가 띄우는 Jupyter 커널이 시작될 때 Plotly의 MathJax 주입을 끕니다.
- `scripts/install_kernel_hook.py`: 위 파일을 실행하는 IPython 시작 훅을 설치합니다 (컴퓨터마다 1회). 이 블로그를 렌더할 때만 동작하고 다른 노트북에는 영향이 없습니다.
- `scripts/check_plotly_mathjax.py`: 렌더 후 검사. 훅이 설치되지 않아 MathJax가 들어갔다면 렌더를 실패시키고 해결 방법을 출력합니다.
