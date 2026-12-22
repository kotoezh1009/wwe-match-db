#!/usr/bin/env python3
from pathlib import Path
import re

p = Path("index.html")
s = p.read_text(encoding="utf-8")
old = """            // Первая попытка — короткая, чтобы страница быстро показала хоть что-то.
            const first = await fetchAllMatchesTimed(5000);
            let data = first.data;
            let error = first.error;

            if (error) {
                // Медленная сеть: даём базе больше времени, иначе список останется
                // на встроенных данных сайта — без оценок и правок, сохранённых в БД.
                await new Promise(function (r) { setTimeout(r, 700); });
                const retry = await fetchAllMatchesTimed(12000);
                if (!retry.error) { data = retry.data; error = null; }
            }
"""
new = """            // Не блокируем первый показ сайта долгими повторами запроса.
            // Через 2 секунды показываем кэш/встроенные матчи, а БД обновляем в фоне.
            const first = await fetchAllMatchesTimed(2000);
            let data = first.data;
            let error = first.error;
"""
if old not in s:
    raise SystemExit("Expected loadAllMatches timeout/retry block not found; no changes made.")
s = s.replace(old, new, 1)
p.write_text(s, encoding="utf-8")
print("Changed initial matches wait from up to ~17.7s to 2s; slow DB refresh remains in background.")
