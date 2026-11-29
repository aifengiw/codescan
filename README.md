# codescan

![CI](https://github.com/aifengiw/codescan/actions/workflows/ci.yml/badge.svg)

Статический анализатор кода: ищет TODO/FIXME, длинные строки и опасные конструкции.

## Установка и запуск

    pip install -e .
    codescan src/ --format json --fail-on warning

## Коды возврата

- 0: проблем выше порога нет
- 1: найдены проблемы
- 2: ошибка запуска
