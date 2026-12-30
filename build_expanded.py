# -*- coding: utf-8 -*-
import pathlib, build_corpus as bc
OUT=pathlib.Path(__file__).resolve().parent
extras=[x.strip() for x in (OUT/'extra_docs.txt').read_text(encoding='utf-8').splitlines() if x.strip()]
bc.SELECTED = bc.SELECTED + extras
bc.build()
