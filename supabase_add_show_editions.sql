-- Таблица для дополнительных выпусков и переименования карточек шоу.
create table if not exists public.show_editions (
    id uuid primary key default gen_random_uuid(),
    promotion_id text not null,
    family_key text not null,
    source_show_name text not null,
    display_name text not null,
    event_date date,
    created_at timestamptz not null default now(),
    constraint show_editions_unique_source unique (promotion_id, family_key, source_show_name)
);

alter table public.show_editions enable row level security;

drop policy if exists "Public can read show editions" on public.show_editions;
create policy "Public can read show editions"
    on public.show_editions for select
    to anon, authenticated
    using (true);

drop policy if exists "Authenticated admins can manage show editions" on public.show_editions;
create policy "Authenticated admins can manage show editions"
    on public.show_editions for all
    to authenticated
    using (true)
    with check (true);

grant select on public.show_editions to anon, authenticated;
grant insert, update, delete on public.show_editions to authenticated;
