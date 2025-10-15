#!/bin/bash

pandoc --pdf-engine=xelatex -V geometry:a4paper -V geometry:margin=1in --template eisvogel.latex --toc --toc-depth=2 --top-level-division=chapter -s title.md emptyline.txt intro.md emptyline.txt -o soft-arch-2025.pdf
