# blog

https://kwangsungjun.github.io/blog/ — [Quarto](https://quarto.org) 블로그.

## 로컬 환경 (컴퓨터마다 1회)

1. [Quarto](https://quarto.org/docs/get-started/) 1.11 이상 설치
2. `pip install -r requirements.txt`
3. `python scripts/install_kernel_hook.py` (아래 "Plotly와 수식" 참고)

## 새 글 쓰기

세 가지 샘플 글이 곧 템플릿입니다.

| 종류 | 템플릿 | 들어 있는 것 |
|---|---|---|
| 수학 | `posts/sample-math/` | 정의·보조정리·정리·따름정리·증명, 번호 붙은 수식과 참조, 인용, 각주, 매크로 |
| 실험 | `posts/sample-experiment/` | 설정 표, 코드, 그림/표 캡션과 참조, 재현성 정보 |
| 인터랙티브 | `posts/sample-interactive/` | Observable JS 슬라이더, Plotly 3D, Python→브라우저 데이터 전달 |

```bash
python scripts/new_post.py math "My Title"        # 또는 experiment / interactive
quarto preview                                    # 저장할 때마다 자동 새로고침
```

새 글은 `draft: true`로 생성되어 목록에 보이지 않습니다. 완성되면 그 줄을 지우세요.

### 배포

1. 코드가 있는 글은 `quarto render posts/<글 폴더>/index.qmd`로 실행합니다. 결과는 `_freeze/`에 저장됩니다.
2. `_freeze/`까지 함께 commit하고 master에 push합니다.
3. GitHub Actions가 `gh-pages` 브랜치로 배포합니다. CI는 코드를 다시 실행하지 않습니다.

## 문법 요약

각 템플릿 맨 위 주석에 전체 목록이 있습니다.

| 무엇 | 쓰는 법 | 참조 |
|---|---|---|
| 수식 | `$$ ... $$ {#eq-name}` | `@eq-name` |
| 정리류 | `::: {#thm-name}` (`def`, `lem`, `cor`, `exm`도 동일) | `@thm-name` |
| 증명 / 비고 | `::: {.proof}` / `::: {.remark}` | |
| 그림 (코드) | `#| label: fig-name` + `#| fig-cap: "..."` | `@fig-name` |
| 표 (코드) | `#| label: tbl-name` + `#| tbl-cap: "..."` | `@tbl-name` |
| 인용 | `references.bib`에 추가 후 `[@key]` | |
| 매크로 | `_macros.qmd`에 정의 (`\E`, `\P`, `\R`, `\norm{x}` …) | |

`:::` 앞뒤에는 반드시 빈 줄을 두세요.

## Plotly와 수식

Plotly의 노트북 렌더러는 그림마다 자체 MathJax 3을 넣어 Quarto의 MathJax를 덮어씁니다. 그러면 페이지의 모든 수식이 깨집니다.

- `scripts/kernel_startup.py`: Quarto가 띄우는 Jupyter 커널이 시작될 때 이 주입을 끕니다.
- `scripts/install_kernel_hook.py`: 위 파일을 실행하는 IPython 시작 훅을 설치합니다 (컴퓨터마다 1회). 이 블로그를 렌더할 때만 동작합니다.
- `scripts/check_plotly_mathjax.py`: 렌더 후 검사합니다. 주입된 MathJax가 남아 있으면 렌더를 실패시키고 해결 방법을 출력합니다.
