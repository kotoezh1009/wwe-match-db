-- Добавляет отдельное поле промоушена, не удаляя и не изменяя существующие матчи.
alter table public.matches
add column if not exists promotion_id text;
